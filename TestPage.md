Here's how Ray build libmysql for the Mac.

Download the mysql c connector (I used mysql-connector-c-6.0.2) and untar it.

MySQL uses CMAKE, so you need to have it installed. Remove it immediately
after this process, because CMAKE CAUSES CANCER.

I edited the CMakeLists.txt file, to comment out these lines near the bottom,
which otherwise caused complaints.

  1. IF(EXISTS &quot;COPYING&quot;)
  2. SET(CPACK_RESOURCE_FILE_LICENSE &quot;COPYING&quot;)
  3. ELSE(EXISTS &quot;COPYING&quot;)
  4. SET(CPACK_RESOURCE_FILE_LICENSE &quot;LICENSE.mysql&quot;)
  5. ENDIF(EXISTS &quot;COPYING&quot;)
  6. SET(CPACK_PACKAGE_DESCRIPTION_FILE &quot;README&quot;)

This is the cmake command I used: [http://cellprofiler.org/wiki/index.php/Main
_Page](http://cellprofiler.org/wiki/index.php/Main_Page) /Applications/CMake\
2.8-4.app/Contents/bin/cmake -G &quot;Unix Makefiles&quot; -D
CMAKE_CXX_COMPILER=/usr/bin/g++-4.0 -D CMAKE_C_COMPILER=/usr/bin/gcc-4.0 -D
CMAKE_OSX_DEPLOYMENT_TARGET=10.5 -D
CMAKE_OSX_SYSROOT=/Developer/SDKs/MacOSX10.5.sdk -D
CMAKE_INSTALL_PREFIX=/usr/local/mysql-universal-mac .

The MySQL cmake setup doesn't allow separating the build and source
directories, as far as I can tell.

After running the command above, I ran make, and make install.

Then, I adjusted my PATH to make sure the right mysql_config was found
PATH=/usr/local/mysql-universal-
mac/bin:$PATHhttp://cellprofiler.org/wiki/index.php/Main_Page and ran pip: pip
install -f [http://downloads.sourceforge.net/project/mysql-python/mysql-
python/1.2.3/MySQL-
python-1.2.3.tar.gz](http://downloads.sourceforge.net/project/mysql-python
/mysql-python/1.2.3/MySQL-python-1.2.3.tar.gz) MySQL

Then, I could run python as so: DYLD_LIBRARY_PATH=/usr/local/mysql-universal-
mac/lib python

The DYLD bit could be avoided if I had made links from /usr/local/lib to the
/usr/local/mysql-universal-mac/lib/* files.

