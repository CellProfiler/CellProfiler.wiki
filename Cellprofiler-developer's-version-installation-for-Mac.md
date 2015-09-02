The methods that work
=====================

(and some that may or may not <https://github.com/CellProfiler/CellProfiler/wiki/Mac-installation-instructions---experimental>)

Accessing CellProfiler 2.0 source code
--------------------------------------

If you need to install Git, you can download it from [git-scm.com](http://git-scm.com/).

Clone the CellProfiler repository from <https://github.com/CellProfiler/CellProfiler/> (or from your own fork of that repository).

Installing an appropriate version of XCode
------------------------------------------

Gfortran only works with particular versions of Xcode. At the moment, the supported versions are:

-   XCode 3.1.4 on OS X 10.5.x
-   XCode 3.2.2/3.2.3 -- 4.0 on OS X 10.6.x
-   XCode 4.1 or newer on OS X 10.7.x
-   XCode 5.1 on OS X 10.9

Note that it is possible to have multiple versions of Xcode installed. Use `xcode-select` to switch between the installed versions.

How to get Xcode:

-   Xcode 3.2.6 can be downloaded from [Apple](https://developer.apple.com/downloads/index.action) if you have a free developer account.
-   Xcode 4 for Lion can be installed from the Mac App Store.
-   The Broad's Self Service app no longer has Xcode 3, but it does have Xcode 4.

If you need to uninstall Xcode at any point, the procedure is: `sudo /Developer/Library/uninstall-devtools --mode=all`

### Install XCode command-line tools

After installing XCode, <b>you need to install the command-line tools</b> by starting Xcode, going to Preferences, click on "Downloads" in the toolbar, and click the "Install" button on the line "Command Line Tools."

-   In 10.9, Xcode 5.1 seems to work ok, but you need to install the command-line tools this way:

`xcode-select --install `

and follow the prompts.

Or this seems more official and worked for me (dlogan 2014-08-01)

[`https://developer.apple.com/downloads/index.action`](https://developer.apple.com/downloads/index.action)

and filter with "command line"

Install an appropriate version of Python
----------------------------------------

If you need to, you can delete an old python framework installations [as described](http://stackoverflow.com/questions/3819449/how-to-uninstall-python-2-7-on-a-mac-os-x-10-6-4).

On Mac OS X 10.5, you should install a 32-bit build of Python 2.7. On Mac OS X 10.6 and above, you should install a universal (32-bit and 64-bit) build of Python 2.7. The builds can be downloaded from [python.org](http://python.org/download/).

Note that you need to install this on MacOS X 10.9 even though it comes with Python 2.7 because the python that comes with the operating system will not run in 32-bit mode.

After installing, verify that typing `python` gives you python build you just installed. The command `type -a python` shows which pythons are found in which order in your path.

Install virtualenv
------------------

Download the virtualenv source code from [PyPI](http://pypi.python.org/pypi/virtualenv#downloads), unpack it, and install it with

`   sudo /usr/local/bin/python setup.py install --prefix /usr/local`

Install wxPython
----------------

Download [wxPython2.8-osx-unicode-2.8.12.1-universal-py2.7.dmg](http://downloads.sourceforge.net/wxpython/wxPython2.8-osx-unicode-2.8.12.1-universal-py2.7.dmg) from [wxpython.org](http://www.wxpython.org/download.php) and install.

If you get the message "The disk image is damaged," it's because the dmg or the installer is not properly signed. The solution is to make MacOS X forget that it was downloaded from the internet: \`xattr -xc wxPython2.8-osx-unicode-2.8.12.1-universal-py2.7.dmg\`

NOTE: xattr didn't work for me, but this command below worked, from here [1](http://stackoverflow.com/questions/16638977/trying-to-install-wxpython-on-mac-osx):

`   sudo installer -pkg /Volumes/wxPython2.8-osx-unicode-2.8.12.1-universal-py2.7/wxPython2.8-osx-unicode-universal-py2.7.pkg/ -target /`

Installing the rest of CP's dependencies using Homebrew
-------------------------------------------------------

You can optionally choose a minimum target OS by defining the MACOSX\_DEPLOYMENT\_TARGET environment variable, e.g.:

`   export MACOSX_DEPLOYMENT_TARGET=10.7`

This should only be done if you plan to redistribute CellProfiler.

1.  git clone <git://github.com/CellProfiler/homebrew.git> CPhomebrew
    -   Note: If you are running Mountain Lion (OS 10.8), there is a CPhomebrew branch for this version: <https://github.com/CellProfiler/homebrew/tree/mountain-lion>

2.  CPhomebrew/bin/brew install -v cellprofiler-dev

Vebjorn got the following error:

`   src/ft2font.h:14:10: fatal error: 'ft2build.h' file not found`

and had to comment out the following lines in CPhomebrew/Library/Formula/cellprofiler-dev.rb (related to matplotlib)

`# Cloning matplotlib from git takes a long time, so download just the source we need.`
`# This is a special version with tkagg turned off as a display option.`
`# The last bit is a tag, but this downloads as a .tar.gz.`
`/usr/bin/curl -k `[`https://github.com/thouis/matplotlib/tarball/v1.0.1-notkagg`](https://github.com/thouis/matplotlib/tarball/v1.0.1-notkagg)` -L -o /tmp/matplotlib.tgz`
`# We need to use the 32 version of python we created above for matplotlib, as it uses wx.`
`PKG_CONFIG_PATH=/usr/lib/pkgconfig:/usr/X11R6/lib/pkgconfig:${HBPREFIX}/lib/pkgconfig ./python32 ./pip  install /tmp/matplotlib.tgz`
`/bin/rm /tmp/matplotlib.tgz`

and replace them with

`./pip install git+git://github.com/matplotlib/matplotlib.git`

(Just pip install matplotlib didn't work because the released version of matplotlib didn't work with clang.)

The same fix was effective for the following error, which Vebjorn got on 2013-01-25:

`agg24/include/agg_renderer_outline_aa.h:1368:45: error: binding of reference to type 'agg::line_profile_aa' to a value of type 'const agg::line_profile_aa' drops qualifiers`

Lee got the following error:

`   /usr/bin/arch -x86_64 /Users/build/homebrew/Cellar/cellprofiler-dev/1/../../cellprofiler-dev-python/1/cpdev/bin/python -c import h5py; print h5py.version.version_tuple`
`   Traceback (most recent call last):`
`     File "`<string>`", line 1, in `<module>
`     File "/Users/build/homebrew/Cellar/cellprofiler-dev-python/1/cpdev/lib/python2.7/site-packages/h5py/__init__.py", line 1, in `<module>
`       from h5py import _errors`
`   ImportError: dlopen(/Users/build/homebrew/Cellar/cellprofiler-dev-python/1/cpdev/lib/python2.7/site-packages/h5py/_errors.so, 2): Library not loaded: /usr/local/HDF5-universal/lib/libhdf5.7.dylib`
`     Referenced from: /Users/build/homebrew/Cellar/libhdf5-universal/1/lib/libhdf5_hl.dylib`
`     Reason: image not found`
`   ...boring part removed...`
`   Error: Failed executing: /usr/bin/arch -x86_64/Users/build/homebrew/Cellar/cellprofiler-dev/1/../../cellprofiler-dev-python/1/cpdev/bin/python -c import\ h5py;\ print\ h5py.version.version_tuple (cellprofiler-dev.rb:71)`

This is caused by Python not operating in the homebrew virtual environment. I was able to successfully complete the installation like this:

`   . CPhomebrew/bin/activate-cpdev`
`   CPhomebrew/bin/brew install -v cellprofiler-dev`

Starting CellProfiler
---------------------

You can start the virtualenv with the following command:

`. CPhomebrew/bin/activate-cpdev`

You should now be able to navigate to CellProfiler source code directory and start CellProfiler:

`pythonw32 CellProfiler.py`
