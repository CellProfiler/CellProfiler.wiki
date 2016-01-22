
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
