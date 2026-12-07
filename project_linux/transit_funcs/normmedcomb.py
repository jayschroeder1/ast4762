#!/usr/bin/env python
# coding: utf-8

# In[1]:


import numpy as np


# In[2]:


def normmedcomb(data, normreg=None):
    '''
    Normalize each frame in a stack by its median in a chosen region,
    then median-combine the normalized frames into a single image.

    Parameters
    ----------
    data : numpy.ndarray
        3D array of images with shape (nframes, ny, nx).

    normreg : tuple, optional
        Region used to compute each frame's normalization factor, given
        as ((y1, x1), (y2, x2)). The slice is data[:, y1:y2, x1:x2], so
        (y1, x1) is included and (y2, x2) is excluded. Default is None,
        which uses the whole frame.

    Returns
    -------
    normmed : numpy.ndarray
        2D array with shape (ny, nx): the median, over all frames, of
        the normalized frames.

    normfactor : numpy.ndarray
        1D array with shape (nframes,): the median of each frame within
        normreg, used to normalize that frame.

    Example
    -------
    >>> import numpy as np
    >>> data = np.ones((5, 32, 32)) * np.arange(1, 6)[:, None, None]
    >>> normmed, normfactor = normmedcomb(data)
    >>> normfactor
    array([1., 2., 3., 4., 5.])
    >>> normmed.shape
    (32, 32)

    Updates
    -------
    '''
    nframes, ny, nx = data.shape     #defining variables for the frame

    if normreg is None:               #determines how the frame will be treated depending on #whether or not a region is defined
        normreg = ((0, 0), (ny, nx))
    (y1, x1), (y2, x2) = normreg

    normfactor = np.median( data[:, y1:y2, x1:x2], axis=(1,2) )   #calculates normalization factors
    normdata = data / normfactor[:, np.newaxis, np.newaxis]       #normalizing each factor
    normmed = np.median( normdata, axis=0 )                       #performs median-combination on the normalized frames

    return normmed, normfactor


# In[ ]:




