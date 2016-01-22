
This wiki orients developers to CellProfiler-related resources, the structure of CellProfiler’s code, the details of how modules function, the proper use of settings and their display in the user interface, and how image and object measurements are processed and stored.

Developer resources
-------------------

### Source code

The source code for the CellProfiler project is hosted in Git repositories administered by GitHub. The code can be checked out from these locations:

-   CellProfiler 2.0 (Python 2.5): <https://github.com/CellProfiler/CellProfiler/>
-   CellProfiler Analyst 2.0 (Python 2.5): <https://github.com/CellProfiler/CellProfiler-Analyst/>

Deprecated versions, no longer actively developed:

-   CellProfiler 1.0 (MATLAB, no longer under development): <https://github.com/CellProfiler/CellProfiler1.0>
-   CellProfiler Analyst 1.0 (Java 1.6, no longer under development): <https://svn.broadinstitute.org/CellProfiler/trunk/oldCPA/>

### Trunk Builds

We perform regular builds of our source code for both CellProfiler and CellProfiler Analyst. They are not as heavily vetted as our releases, but are available [here](TrunkBuild "wikilink").

### Mailing Lists

In December 2015, we discontinued the use of the CP-dev mailing list. Please post and questions or comments to the CellProfiler forum.

- For CellProfiler developers: [CP-Dev](http://forum.cellprofiler.org/c/CP-dev)
- For CellProfiler Analyst developers: [CPA-Dev](http://forum.cellprofiler.org/c/cpa-dev)

### Release notes

Release note [summaries](https://github.com/CellProfiler/CellProfiler/wiki/CellProfiler-release-notes) and [detailed descriptions](https://github.com/CellProfiler/CellProfiler/wiki/CellProfiler-release-notes:-detailed) are available for each version of CellProfiler.

### Bugs and Feature Requests

Most users should use the [CellProfiler forum](http://cellprofiler.org/forum/) to ask for help and report issues. We monitor the forum and may be able to help you find a workaround for the problem. If you have discovered a new bug, we will take care of filing a bug report on your behalf and include all necessary technical information.

The [issue tracker](https://github.com/CellProfiler/CellProfiler/issues) on Github is primarily for developer of CellProfiler and related software. There is a [special form](http://cellprofiler.org/issues/) for submitting new issues with attachments. If you use this form for reporting bugs, please attach sufficient information to reproduce the bug. For many bugs, it is appropriate to attach a CellProfiler pipeline and an image.

### Roadmap

The developer community contributes to a [Roadmap](https://github.com/CellProfiler/CellProfiler/wiki/CellProfiler-roadmap) for future development of CellProfiler.

Installation
------------

-   [CellProfiler Developer's version installation for Linux](https://github.com/CellProfiler/CellProfiler/wiki/CellProfiler-Developer's-version-installation-for-Linux)
-   [CellProfiler Developer's version installation for PC](https://github.com/CellProfiler/CellProfiler/wiki/CellProfiler-Developer's-version-installation-for-PC)
-   Installation instructions for compiled versions of CellProfiler are available at [www.cellprofiler.org](http://www.cellprofiler.org).

Creating/retrieving executables
-------------------------------

-   [Creating a standalone .exe on the PC](Creating_a_standalone_.exe_on_the_PC "wikilink")
-   Compiled, bleeding-edge versions of CellProfiler are available as [trunk builds](TrunkBuild "wikilink").
-   Release versions (including past versions) are available at [www.cellprofiler.org](http://www.cellprofiler.org).

Running CellProfiler from the command line
------------------------------------------

For a full list of command-line options, run CellProfiler like this:

`python CellProfiler.py --help`

To run CellProfiler 2.X without the graphical user interface, use this:

`python CellProfiler.py -c -r -i ~/my_image_directory -o ~/my_output_directory -p ~/my_pipe.mat`

On Mac OS X, to run a compiled install of CellProfiler 2.X without the graphical user interface (add ' --help' to the end to see all the switches),

`arch -i386 /Applications/`<YOUR_CP_APP_NAME>`/Contents/MacOS/CellProfiler`

### In a LIMS/cluster environment

[This page](Adapting-CellProfiler-to-a-LIMS-environment "wikilink") has a detailed discussion of issues and strategies involving integrating CellProfiler into a LIMS or cluster environment. The page also has a list and explanation of the CellProfiler command-line switches that are designed to be used in an integration.



Producing the Manual
--------------------

The following procedure will create a PDF manual composed of the module and non-module help with a table of contents for each

-   Make sure you've svn updated to the head version for the most recent help text.
-   From the CellProfiler directory, run *CellProfiler.py --html*. This command will create a folder called located at *CellProfiler\_Manual\_(cp\_svn\_version)* containing the HTML files of svn version *(cp\_svn\_version)*. If you want a specific output directory, use *CellProfiler.py --html -o (output\_dir\_path)*.
-   In Adobe Acrobat, goto *File &gt; Create PDF... &gt; From Web Page...* **This step requires the professional version of Acrobat**.
-   Point the URL to the *index.html* file in the *CellProfiler\_Manual* folder. Also, make sure that *Get entire site* is selected (click *Capture Multiple Levels* for Adobe 9.0+ first to get this option)
-   In *Settings..*
    -   Under *General*, uncheck *Place headers and footers on new page*
    -   Under *Page layout*, change the margins to 0.25 for all margins
-   Since the images are embedded within the document, the PDF can be rather large. To reduce the file size, re-save the document in Adobe using *Document &gt; Reduce File Size* and chose the latest version of Acrobat you want the PDF to be compatible with. Choosing Acrobat 4.0 and later will reduce the file to ~1/5 the original size.
-   After creating the PDF, to insert page numbers, do the following with the PDF open in Acrobat Pro
    -   Select *Document &gt; Header & Footer &gt; Add...*
    -   Click in the Center Footer Text box and then click *Insert Page Number*.
    -   Set the top and bottom margins to 0.25 inches (or whatever you've chosen for the Page Layout above)
    -   Click *Page Range Options...*, select the *Pages from* radio button and enter the beginning page for the numbering to begin. This should be the first page after the Table of Contents.
    -   Click OK, and then OK again to add the text.


