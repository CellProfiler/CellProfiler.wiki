Running CellProfiler from Source on Windows (as of v4). 
--------------------------------------
These instructions are for installing the upcoming version of CellProfiler, which will run on Python 3. To install the current 3.1.9 release, see [this page.](https://github.com/CellProfiler/CellProfiler/wiki/Source-installation-(Windows)/e208c4f38cad30d21a3062a5dcf74788811aa39c)


[*Note: an alternative Windows installation is available using miniconda.*](https://github.com/CellProfiler/CellProfiler/wiki/Conda-Installation)
-   To obtain the source code from our GitHub repository, you will need to install Git: [instructions](https://git-scm.com/book/en/v2/Getting-Started-Installing-Git)
-   For those adverse to command lines, we recommend using [GitHub for Windows](http://windows.github.com/) (GFW) or [GitKraken](https://www.gitkraken.com/)
-   After installing GFW, to clone the CellProfiler GitHub repo, do the following:
    -   Sign in to your GitHub account on GFW and on the website
    -   Browse to the [CellProfiler GitHub page](https://github.com/CellProfiler/CellProfiler)
    -   On the webpage, click Clone or download -> Open in Desktop
    -   It should prompt for the location of the cloned repo. By default, it will place the repository under C:\\Users\\&lt;username&gt;\\Documents\\GitHub (in Windows 7/Vista). If you want to place it elsewhere, you can move the cloned folder to a location of your choosing. If you select "Open this repo" in GFW (click on the small right arrow), it will ask for the new location which you can specify with "Find It".

Downloading CellProfiler's libraries and dependencies
-----------------------------------------------------

-   Download and install packages for **[Python 3.8](http://www.python.org/downloads/windows)** 64-bit on your machine (older versions of CellProfiler required Python 2.7)
    -   We recommend starting with a fresh install of Python.
    -   If using Windows do NOT use Python XY, as it only installs as 32 bit.
    -   When installing, it's a good idea to enable the "**Add python to path**" option
-   Download the [Microsoft Visual C++ 2008 Redistributable Package](https://www.microsoft.com/en-us/download/details.aspx?id=15336) and its [64-bit SP1](https://www.microsoft.com/en-us/download/details.aspx?id=26368) 
-   Install [Microsoft .NET Framework 3.5 SP1](https://www.microsoft.com/download/details.aspx?id=25150)
-   Install the [C++ Build Tools](https://download.microsoft.com/download/5/f/7/5f7acaeb-8363-451f-9425-68a90f98b238/visualcppbuildtools_full.exe)
-   Install the [Java Runtime Environment](https://java.com/en/download/manual.jsp)
-   Install the [Java Development Kit](http://www.oracle.com/technetwork/java/javase/downloads/index.html)

-   Open Command Prompt
    -   cd into the directory where you cloned CellProfiler
    -   Type `pip install cython`
    -   Type `pip install numpy`
    -   Type `pip install mysqlclient`
    -   Type `pip install -e .`

If you encounter any errors, please get in touch!

Starting CellProfiler
---------------------

-   At this point, CellProfiler is installed!  You may now run CellProfiler by typing `cellprofiler` from the command line