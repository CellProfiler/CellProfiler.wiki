Prereqs
=======

#### VENV

There is a [Makefile for Virtual Environment](Makefile_for_Virtual_Environment "wikilink") that runs all the commands to the point that the virtual environment is set up on a new system.

This is the easiest way to get all the non-python libraries installed, even if you decide to use a different version of Python.

**Alternatively** you may follow the instructions here: [CP Library Prereqs](CP_Library_Prereqs "wikilink") and then set up the Virtual Env as follows:
`
  easy_install virtualenv  # if not installed<br>
  virtualenv --no-site-packages CellProfilerVirtualenv<br>
  cd CellProfilerVirtualenv<br>
  source bin/activate<br>
`

-   Next, open the virtual environment makefile (VENV254/lib/python2.5/config/Makefile), and set the following:

`
 CC = gcc-4.0<br>
 CXX = g++-4.0<br>
`

-   run this command in your new virtualenv directory to activate this new virtualenv:

`source bin/activate`

Make sure virtualenv's python default to building universal
-----------------------------------------------------------

(This is only important if you're going to be distributing universal binaries for Mac)

Check CellProfilerVirtualenv/lib/python2.5/config/Makefile. The following variables should look something like this (the important parts are the "-arch" flags, and the /Developer/SDKs/MacOSX10.4u.sdk bits)
`
 BASECFLAGS=     -arch i386 -arch ppc -isysroot /Developer/SDKs/MacOSX10.4u.sdk  -fno-strict-aliasing -no-cpp-precomp -mno-fused-madd -fno-common -dynamic<br>
 LDFLAGS=        -arch i386 -arch ppc -isysroot /Developer/SDKs/MacOSX10.4u.sdk -g<br>
 UNIVERSALSDK=/Developer/SDKs/MacOSX10.4u.sdk<br>
 CONFIG_ARGS=    '-C' '--enable-framework' '--enable-universalsdk=/Developer/SDKs/MacOSX10.4u.sdk' 'LDFLAGS=-g ' 'OPT=-g -O3 '<br>
 MACOSX_DEPLOYMENT_TARGET=10.3<br>
`

It may be necessary to edit the Makefile to use gcc-4.0 explicitly if you have gcc-4.0 and gcc-4.2 installed.

Get local copies of libraries into virtualenv
---------------------------------------------

MySQL might be installed in the wrong place, so you might have to:

`sudo ln -s /usr/local/mysql-5.1.40-osx10.4-universal/ /usr/local/mysql`

Install wxpython using the DMG, and just copy wxredirect.pth (intalled in the default python's site-packages) to the virtualenv's site-packages.

-   You probably want one of the dmgs here <http://sourceforge.net/projects/wxpython/files/wxPython/2.8.11.0/>
-   Note: For me (dlogan), I needed to do some digging to find my site-packages. But once I did, used:

`cp /Library/Frameworks/Python.framework/Versions/2.5/lib/python2.5/site-packages/wxredirect.pth ~/make_compiled_CP/VENV254/CellProfilerVirtualenv/lib/python2.5/site-packages/`

Install [pip](http://pypi.python.org/pypi/pip) (I needed to, at least --[Dlogan](User:Dlogan "wikilink") 17:42, 30 April 2010 (UTC))

`easy_install pip`

Make sure you've activated the new Virtual Environment

`source VENV254/bin/activate`

Then follow these instructions and run the pip commands. (note: some commands required sudo for me since they installed some files outside of the venv --[Afraser](User:Afraser "wikilink") 22:17, 29 January 2011 (UTC)) `
 sudo pip install Cython==0.12.1<br>
 pip install Decorator<br>
 sudo pip install nose<br>
 sudo pip install -e 'svn+http://svn.scipy.org/svn/numpy/tags/1.4.1#egg=numpy'<br>
 pip install -e 'svn+http://svn.scipy.org/svn/scipy/tags/0.8.0rc3#egg=scipy'<br>
 pip install -e 'svn+http://pylibtiff.googlecode.com/svn/trunk#egg=pylibtiff'<br>
 pip install -f http://downloads.sourceforge.net/project/mysql-python/mysql-python/1.2.3/MySQL-python-1.2.3.tar.gz MySQL<br>
 sudo pip install -f http://dist.repoze.org/ -U PIL<br>
 pip install -f http://downloads.sourceforge.net/project/matplotlib/matplotlib/matplotlib-0.99.1/matplotlib-0.99.1.2.tar.gz matplotlib<br>
 #<br>
 # install pythonw, if you can't run a simple wx example in the virtualenv, e.g. http://wiki.wxpython.org/Simple%20wx.Notebook%20Example<br>
 # http://github.com/gldnspud/virtualenv-pythonw-osx<br>
<br>
 # Install scikits.learn if you want to use SVM classifier in CPA <br>
 pip install -f http://pypi.python.org/packages/source/s/scikits.learn/scikits.learn-0.8.tar.gz scikits.learn<br>
`

Check the virtualenv for correct libraries and universality (see [\#Checking\_the\_distribution](#Checking_the_distribution "wikilink"), below).

You may want to make pythonw the default python in the virtualenv. afraser had to do this:
`
 mv VENV254/bin/python VENV254/bin/python_vanilla<br>
 mv VENV254/bin/pythonw VENV254/bin/python<br>
`

At this point, you should be able to check out and run CellProfiler in the virtualenv.

Building with setup.py py2app
-----------------------------

If you're going to be building with py2app, run this patch script in your virtualenv directory making sure to activate it first: <http://broadinstitute.org/~afraser/patch_venv_for_py2app.zip>

Then

` pip install py2app`

After that, you can run `
  python CellProfiler.py # to build the extensions<br>
  python setup.py py2app<br>
`

Note:

-   if py2app 0.5.2 fails in build\_app.py when calling copy\_file(), comment out lines 778-790 (from `if os.path.exists(os.path.join(sys.prefix, ".Python")):` to `else:` and indent `self.copy_file(sys.executable, execdst)` in the else clause. --[Afraser](User:Afraser "wikilink") 19:58, 5 January 2011 (UTC)

Checking the distribution
-------------------------

All of the following commands must be executed within trunk/CellProfiler/dist/

Remove all x86\_64 entries from the universal .so files:

` find . -name \*.so | xargs -n 1 -I % lipo % -remove x86_64 -output %`

Check that you have used the correct universal libraries by running `
  cd dist<br>
  find . -name \*.o -o -name \*.so | xargs file<br>
`

everything should look like this:
`
  .../Contents/Resources/lib/python2.5/lib-dynload/zlib.so:                         Mach-O universal binary with 2 architectures<br>
  .../Contents/Resources/lib/python2.5/lib-dynload/zlib.so (for architecture i386): Mach-O bundle i386<br>
  .../Contents/Resources/lib/python2.5/lib-dynload/zlib.so (for architecture ppc):  Mach-O bundle ppc<br>
` not like this:
 .../Contents/Resources/lib/python2.5/scipy/ndimage/\_nd\_image.so: Mach-O bundle i386 A command that will fail if these are bad is:

`   ! find . -name \*.o -o -name \*.so | xargs file | grep -v "for architecture" | grep -v 'binary with [234] architectures'`

To fix any libgcc\_s problems. (These are caused by py2app, I believe)

` find . -name \*.so | xargs -n 1 install_name_tool -change @executable_path/../Frameworks/libgcc_s.1.dylib /usr/lib/libgcc_s.1.dylib`
` find . -name \*.so | xargs -n 1 install_name_tool -change /usr/local/lib/libgcc_s.1.dylib /usr/lib/libgcc_s.1.dylib`

To check if libgcc\_s problems exist in the first place, do the following BEFORE doing the fix above:

` find . -name \*.so| xargs -n 1 otool -L | grep gcc_s`

Check for any lines that look like:

` @executable_path/../Frameworks/libgcc_s.1.dylib (compatibility version 1.0.0, current version 1.0.0)`

or

` /usr/local/lib/libgcc_s.1.dylib`

Packaging
---------

Put the .app and the manual into a directory named CellProfiler\_2.0\_rXXXX (XXXX = svn revision), and run:

` hdiutil create -imagekey zlib-level=9 -srcfolder CellProfiler_2.0_rXXXX CellProfiler_2.0_rXXXX.dmg`

HDF5 and h5py
-------------

afraser: the below instructions didn't work for me, but Ray's build script did with some modification. Posted here: [HDF5 install script](HDF5_install_script "wikilink")

At some point, we should use [these instructions](http://www.kyngchaos.com/macosx/build/hdf) for building a universal HDF5 library. For now, we just build a 32-bit version.

Get the HDF5 1.8.7 sources from [1](http://www.hdfgroup.org/HDF5/release/obtain5.html)

Configure and build with:

` export CFLAGS=' -mmacosx-version-min=10.4 -O -g -isysroot /Developer/SDKs/MacOSX10.4u.sdk -arch i386 -arch ppc'`
` export LDFLAGS='-arch i386 -arch ppc'`
` ./configure --disable-dependency-tracking --prefix=/XXX/Some/Path/HDF5_INSTALL`
` make`
` make install`

Then grab the latest version of h5py from [2](http://code.google.com/p/h5py/downloads/list). (Lee and I have been using the easy\_install version, which is 1.4.0-beta2, but I'm pretty sure 2.0 will work.) Unpack it, and run:

` python setup.py build --hdf5=/XXX/Some/Path/HDF5_INSTALL`
` python setup.py test`
` python setup.py install`

You may need to add "arch -arch i386" before the python calls, above.
