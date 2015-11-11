We have zipped the Python directory of our 64-bit Windows build machine. You could install the CellProfiler dependencies piece-by-piece into your Python development environment and that's probably the right way to do things, but alternatively, you can take our development environment as a whole and unzip it on your machine and, voila, ours is yours and you have what we build on.

The following instructions have worked four times out of four so far:

* Install Microsoft.net framework v4 if not already present (http://www.microsoft.com/en-us/download/details.aspx?id=22833)
* Install Microsoft SDK v7 (http://www.microsoft.com/en-us/download/details.aspx?id=8279)
* In the start menu, navigate to the Microsoft Windows SDK v7.1/Windows SDK 7.1 Command Prompt. Right mouse button click on the application and select "Pin to start menu"
* Go to the copy pinned to the start menu. Right mouse button click on the application and select "Properties". Change the target to C:\Windows\System32\cmd.exe /E:ON /V:ON /T:0E /K "C:\Program Files\Microsoft SDKs\Windows\v7.1\Bin\SetEnv.cmd" **/release /x64**
* Install the Java SE Development kit Windows x64 version: http://www.oracle.com/technetwork/java/javase/downloads/jdk7-downloads-1880260.html
* Download and unzip cpwin64bld_env.zip (~~http://cellprofiler.org/linked_files/cpwin64bld_env.zip~~) to C:\
* Add C:\Python27 to your path
* Download the file http://cellprofiler.org/linked_files/python27.dll. Copy it to c:\Windows\System32 (you may need to copy it to another folder and copy it from the other folder to c:\Windows\System32 because of permissions).
* Define the environment variables, MSSdk = 1 and DISTUTILS_USE_SDK=1
* Install GIT for windows (but if you are here, chances are you have?) (https://code.google.com/p/msysgit/downloads/list?q=full+installer+official+git)
* Clone CellProfiler's GIT repository into your development directory: git clone https://github.com/CellProfiler/CellProfiler.git
* Open up the Windows SDK 7.1 Command Prompt you created, navigate to your CellProfiler directory
* Type "python CellProfiler.py"