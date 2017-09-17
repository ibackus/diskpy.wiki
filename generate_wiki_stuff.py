#!/usr/bin/env python2
# -*- coding: utf-8 -*-
"""
This script generates useful wiki pages and info.

Created on Sat Sep 16 17:44:14 2017

@author: ibackus
"""

import diskpy
import inspect
import shutil

def remove_whitespace(string):
    return ''.join(string.split())

# -------------------------------------------------------------------
# Generate an info page for the automatically derived arrays
# 
# The info is automatically inserted into a chosen file in the space between
# two lines of: 
#   [//]: # (automatically derived arrays)
# -------------------------------------------------------------------
all_functions = inspect.getmembers(diskpy.utils._derivedarrays, inspect.isfunction)
all_functions = sorted(all_functions, key=lambda x : x[0].lower())
save_file = 'Useful-Tools.md'


searchstr = '[//]: # (automatically derived arrays)'
searchstr = remove_whitespace(searchstr)
    
with open(save_file, 'r') as f:
    flines = f.readlines()
    tag_locs = []
    for i, line in enumerate(flines):
        if remove_whitespace(line) == searchstr:
            tag_locs.append(i)
    if len(tag_locs) != 2:
        raise RuntimeError, "Could not find automatically derived array tag locs in file"
    
with open(save_file + '~', 'w') as f:
    
    for line in flines[0:tag_locs[0]+1]:
        
        f.write(line)
    
    # Print new tag info
    for name, func in all_functions:
        f.write('**' + name + '**: ')
        lines = func.__doc__.split('\n')
        for line in lines:
            if line.strip() != '':
                f.write(line.strip() + '\n')
                
        f.write('\n')
    
    # Print the rest of the file
    for line in flines[tag_locs[1]:]:
        f.write(line)
    

shutil.move(save_file + '~', save_file)
print 'derived array info written to:', save_file

