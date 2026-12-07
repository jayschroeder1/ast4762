#!/usr/bin/env python
# coding: utf-8

# In[2]:


#imports
import os
import numpy as np
from astropy.io import fits

from .set_filename import set_filename


# In[1]:


def read_data( datadir, prefix, suffix, firstset, nsets,
                       nparams, iframe, itime, nprint=10 ):
    '''
    Reading data from Spitzer IRAC subarray BCD files into a 3D data cube
    and a 2D frame parameter array. Once read, extract header information
    frame mid-times as each file is read.

    Parameters
    ----------
    datadir : str
        Directory containing the BCD files.

    prefix : str
        Filename text before the set number.

    suffix : str
        Filename text after the set number.

    firstset : int
        Number of the first subarray set to be read.

    nsets : int
        Number of subarray sets to read, starting from firstset and running 
        through all sets.

    nparams : int
        Number of columns in the frame parameter array.

    iframe : int
        Index of each column in the frame parameter array for each frame number.

    itime : int
        Index of each column in the frame parameter array for the exposure
        time of each frame. Recorded in in MJD (UTC) days.

    nprint : int, optional
        Printing the filename and DATE_OBS of every set file.

    Returns
    -------
    cube : numpy.ndarray
        A 3D array shape defined as (nsets * frames per set, ny, nx), of 
        data from the BCD files in float64.

    params : numpy.ndarray
        A 2D array shape defined as (nsets * frames per set, nparams), with
        one row per frame. Fills only frame number and time columns with the 
        other columns initialy set to zero.

    fpset : int
        Number of frames in one subarray set.

    Example
    -------
    >>> cube, params, fpset = read_transit_data(
    ...     'transit', 'SPITZER_I4_20674048_', '_0000_2_BCD.fits',
    ...     187, 500, 9, 0, 1)

    Updates
    -------
    >>> 15:49:23 Dec 5th, 2026 : updated docstring to include full parameter list
                                 updated returns list
    '''
    #reads the first block to determine the dimensions of the cube
    path = os.path.join( datadir, set_filename(firstset, prefix, suffix) )
    with fits.open(path) as hdul:
        fpset, ny, nx = hdul[0].data.shape
    print( f"Frames in a subarray set: {fpset}  (each frame {ny} x {nx})" )

    #assigning the outputs to varibles n'frames', 'cube', and 'params' to be called in main file
    nframes = nsets * fpset
    cube = np.zeros((nframes, ny, nx))
    params = np.zeros((nframes, nparams))
    print(f"Data cube shape: {cube.shape}")
    print(f"Frame parameter array shape: {params.shape}")
    print(f"Starting at set {firstset}, reading {nsets} sets")

    #looping through each file
    for k in range(nsets):
        setnum = firstset + k
        fname = set_filename(setnum, prefix, suffix)
        with fits.open(os.path.join(datadir, fname)) as hdul:
            hdr = hdul[0].header
            lo = k * fpset
            hi = lo + fpset

            #data will be organized as a set of frames, 'fpset'
            cube[lo:hi] = hdul[0].data

            #start of the first frame,'MJD_OBS' in days
            #EXPTIME and FRAMTIME measured in seconds
            tstart = hdr['MJD_OBS'] + 0.5 * hdr['EXPTIME'] / 86400.0
            dt = hdr['FRAMTIME'] / 86400.0
            params[lo:hi, itime] = tstart + dt * np.arange(fpset)
            params[lo:hi, iframe] = np.arange(lo, hi)

            if k % nprint == 0:
                print(fname, hdr['DATE_OBS'])

    #returns the 3D data cube, 2D frame parameter columns, and the number of frames in one set
    return cube, params, fpset

