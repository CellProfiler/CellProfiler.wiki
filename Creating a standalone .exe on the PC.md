You must have \[http://www.jrsoftware.org/isinfo.php InnoSetup\] and
\[http://www.lfd.uci.edu/\~gohlke/pythonlibs/\#py2exe py2exe\] installed
on your computer.

To make an installer, cd to the CellProfiler directory and run

python windows\_setup.py py2exe msi

This will generate a file named CellProfilerSetup.exe in the ''output''
subdirectory. Double-clicking this file will launch an installer which
will have options for installation location, whether to create desktop
icons, Start Menu folders, etc.
