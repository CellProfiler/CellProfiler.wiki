Running CellProfiler from Source on Windows (as of v4). 
--------------------------------------
These instructions are for installing CellProfiler 4.0+, which will run on Python 3. To install the previous 3.1.9 release, see [this page.](https://github.com/CellProfiler/CellProfiler/wiki/Source-installation-(Windows)/e208c4f38cad30d21a3062a5dcf74788811aa39c)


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
-   Install the [C++ Build Tools](https://visualstudio.microsoft.com/visual-cpp-build-tools/)
    - In the configurator, select the 'Desktop development with C++' option.
-   Install the Java Development kit - [Java11](https://www.oracle.com/java/technologies/javase-jdk11-downloads.html) is the current long-term-supported release that should be supported some time, otherwise you can grab the latest [Java Development Kit](http://www.oracle.com/technetwork/java/javase/downloads/index.html) if its version is not later than what [prokaryote](https://github.com/CellProfiler/prokaryote) supports - to match an to an older version of java check out the [JDK archive](https://jdk.java.net/archive/)
-   Access the [Windows Environment Variables](https://docs.oracle.com/en/database/oracle/r-enterprise/1.5.1/oread/creating-and-modifying-environment-variables-on-windows.html#GUID-DD6F9982-60D5-48F6-8270-A27EC53807D0) and make sure that both JAVA_HOME and JDK_HOME are set to the location of your JDK installation (one or both may be set during the installation process, depending on the exact installer you used and your configuration during install).

-   Open Command Prompt
    -   cd into the directory where you cloned CellProfiler
    -   Type `pip install numpy`
    -   Type `pip install -e .`

If you run into errors, especially any with `cellprofiler_core` in the stack trace, you may want to also clone and install CellProfiler-core from source; if you do this, you will typically need to also pull core whenever pulling your CellProfiler master.

```sh
$ git clone https://github.com/CellProfiler/core.git
$ cd core 
$ pip3 install -e . 
```
If you encounter any other errors, please get in touch!

Starting CellProfiler
---------------------

-   At this point, CellProfiler is installed!  You may now run CellProfiler by typing `cellprofiler` from the command line