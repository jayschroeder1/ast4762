#!/usr/bin/env python
# coding: utf-8

# In[1]:


import numpy as np


# In[2]:


def disk( radius, center, shape ):
    '''
    A function that creates a 2D mask array with the image of a disk.

    Parameters
    ----------
    radius : int or float
        A variable for the radius of a disk.

    center : tuple 
        A variable of coordinates (y, x) regarding the disk's center

    shape : tuple 
        A variable of dimensions (ny, nx) regarding the output of the mask

    Returns
    -------
    mask : numpy.ndarray
        Produces a 2D Boolean array with the given shape. Pixels inside
        or on the disk are True, else they are False.

    Example
    -------
    >>> import numpy as np
    >>> 
    Updates
    -------
    '''
    ycenter, xcenter = center
    ny, nx = shape

    y, x = np.ogrid[:ny, :nx]

    mask = (y - ycenter)**2 + (x - xcenter)**2 <= radius**2

    return mask 


# In[ ]:




