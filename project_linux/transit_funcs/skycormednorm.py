#!/usr/bin/env python
# coding: utf-8

# In[1]:


import numpy as np


# In[2]:


def skycormednorm(objdata, skydata, normreg=None):
    """ 
    A function which subtracts a normalized sky frame from an object frame.

    Parameters
    ----------
    objdata : array_like 
        Variable that takes in a 2D dark-subtracted object frame.

    skydata : array_like
        Variable that takes in a 2D dark-subtracted, normalized 
        sky frame.

    normreg : tuple, optional
        Variable that determines how the data will be 
        treated. It takes in a normalization region
        specified by ( (y1, x1), (y2, x2) ) and calculates
        a normalization factor for each frame. If no region
        is specified, it defaults to taking in the entire image.

    Returns
    -------
    skysub : 2D numpy.ndarray
        An array which contains the sky-subtracted object frame

    Example
    -------
    >>> skysub = skycormednorm(objdata, skydata)
    >>> skysub = skycormednorm( objdata, skydata, normreg=( (100, 100), (500, 500) ) )

    Updates
    -------
    Nov 8, 2026 : completely rewrote the function
    """
    #this is all a FIXED version of the code I wrote initially for this assignment
    ny, nx = skydata.shape
    if normreg is None: 
        normreg = ( (0, 0), (ny, nx) )

    (y1, x1), (y2, x2) = normreg

    normfactor = np.median( objdata[y1:y2, x1:x2] ) / np.median( skydata[y1:y2, x1:x2] )
    normsky = skydata * normfactor
    skysub = objdata - normsky

    return skysub


# In[ ]:




