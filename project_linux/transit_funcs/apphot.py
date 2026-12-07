#!/usr/bin/env python
# coding: utf-8

# In[1]:


import numpy as np
from .disk import disk


# In[2]:


#a function called 'apphot' which does aperture photometry on an image
def apphot( img, mask, rad, inn, out, cen ):
    """ 
    A function which performs aperture photometry on a star.

    Parameters
    ----------
    img : numpy.ndarray
        A 2D image containg and object.

    mask : numpy.ndarray
        A Boolean mask which identifies good and bad pixels 
        as True and False values.

    rad : int or float
        Pixel radius of the photometry aperture disk.

    inn : int or float
        Inner pixel radius of the sky annulus.

    out : int or float
        Outer pixel radius of the sky annulus.

    cen : tuple 
        The approximate center of the object given by (y, x)

    Returns
    -------
    flux : float
        The total background-subtracted flux within aperture.

    sky : float 
        The average sky pixel value within the annulus.

    bad_pix : int
        The number of bad pixels within the aperture.

    Examples
    --------
     >>> y, x = np.indices((21, 21))
    >>> img = np.exp(-((x-10)**2 + (y-10)**2) / (2*2**2))
    >>> mask = np.ones((21, 21), dtype=bool)
    >>> flux, sky, badpix = apphot(img, mask, 6, 7, 10, (10, 10))
    
    Updates
    -------
    >>> Nov 9, 2026 12:02:54 EST : changed variable name 'bad_pix' to 'badpix'
    >>> Nov 9, 2026, 12:09:02 EST : fixed an error in variables 'sub_img' and 'sub_mask'
    >>> Nov 9, 2026, 12:12:31 EST : added variables 'yi' and 'xi'
    >>> Nov 22, 2026, 12:57:12 EST : debugging sub_mask variable and rewriting sections to run 
                                     smoother in the project file; bounds are now dependent on yi
                                     and yx variables, mask is clipped at array edges now, and disk uses 
                                     a more accurate center
    >>> Dec 5, 2026, 18:37:12 EST : fixed examples in 'Examples' section of docstring 
    >>> Dec 6, 2026, 20:18:12 EST : fixed typo in docstring 'Updates' section
    """
    #narrowing the image to the area around a star into a sub-image
    #stops at the edges of the array if the annulus goes off the frame
    ny, nx = img.shape
    y, x = cen
    yi, xi = int(round(y)), int(round(x))
    size = int(np.ceil(out))

    ylo, yhi = max(yi - size, 0), min(yi + size + 1, ny)
    xlo, xhi = max(xi - size, 0), min(xi + size + 1, nx)

    sub_img = img[ylo:yhi, xlo:xhi]
    sub_mask = mask[ylo:yhi, xlo:xhi]

    #converting star position into subframe coordinates
    sub_cen = ( y - ylo, x - xlo )

    #creating an annulus
    out_disk = disk( out, sub_cen, sub_img.shape )
    inn_disk = disk( inn, sub_cen, sub_img.shape )
    sky_mask = out_disk & ~inn_disk & sub_mask

    #calculating the average sky pixel of the entire image and subtracting it
    #from the sub image
    if np.any( sky_mask ):
        sky = np.mean( sub_img[sky_mask] )
    else:
        sky = np.nan
    sub_img = sub_img - sky

    #creating an aperture mask
    aper_mask = disk( rad, sub_cen, sub_img.shape ) 

    #finding and counting the number of bad pixels in the aperture
    badpix = np.sum( aper_mask & ~sub_mask )

    #calculating the total flux from the good pixels
    flux = np.sum( sub_img[aper_mask & sub_mask] )

    #returning the flux of the star, the average sky value, and the number 
    #of bad pixels
    return flux, sky, badpix


# In[ ]:




