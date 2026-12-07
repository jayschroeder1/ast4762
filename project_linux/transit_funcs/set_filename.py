#!/usr/bin/env python
# coding: utf-8

# In[ ]:


#fucntion for building a BCD filename
def set_filename( setnum, prefix, suffix ):
    '''
    Function which bbuilds a BCD filename for one subarray set.

    Parameters
    ----------
    setnum : int
        Subarray set number (the four-digit number in the filename).

    prefix : str
        Filename text before the set number, for example, 'SPITZER_I4_20674048_'.

    suffix : str
        Filename text after the set number, for example, . '_0000_2_BCD.fits'.

    Returns
    -------
    fname : str
        The filename, with the set number zero-padded to four digits.

    Example
    -------
    >>> set_filename(187, 'SPITZER_I4_20674048_', '_0000_2_BCD.fits')
    'SPITZER_I4_20674048_0187_0000_2_BCD.fits'

    Updates
    -------
    '''
    return f"{prefix}{setnum:04d}{suffix}"

