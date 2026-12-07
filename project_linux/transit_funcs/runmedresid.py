#!/usr/bin/env python
# coding: utf-8

# In[ ]:


#imports
import numpy as np
from scipy.signal import medfilt


# In[ ]:


def runmedresid( data, nwin ):
    '''
    A function designed to subtract a running median from a 1D array and
    estimates the scatter of what is left.

    Parameters
    ----------
    data : numpy.ndarray
        1D array, such as flux vs. frame number.

    nwin : int
        Width of the running median in elements. This must be and
        odd number for the function to run properly.

    Returns
    -------
    resid : numpy.ndarray
        Data array minus the running median and shaped to the same 
        length as data. 

    scatter : float
        A standard deviation of resid measured without the first and
        last width values.

    Example
    -------
    >>> import numpy as np
    >>> x = np.zeros( 1001 )
    >>> x[500] = 10.
    >>> resid, scat = runmedresid( x, 11 )
    >>> resid[500]
    10.0

    Updates
    -------
    '''

    resid = data - medfilt( data, nwin )

    #determining the running median excluding the first and last frames
    edge = nwin // 2
    core = resid[edge:-edge]

    scatter = 1.4826 * np.median( np.abs( core - np.median( core ) ) )

    return resid, scatter
    return center[0] + ylo, center[1] + xlo

