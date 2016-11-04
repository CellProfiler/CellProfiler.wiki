**Table of Contents**       *generated with [DocToc](http://doctoc.herokuapp.com/)*

This wiki orients developers to CellProfiler-related resources, the structure of CellProfiler’s code, the details of how modules function, the proper use of settings and their display in the user interface, and how image and object measurements are processed and stored.

Release versions (including past versions) are available at [www.cellprofiler.org](http://www.cellprofiler.org).

# Table of Contents
1. [Source code](#source)
1. [Nightly Builds](#nightly)
1. [Mailing Lists](#mail)
1. [Release notes](#release)
1. [Bugs and Feature Requests](#bug)
1. [Roadmap](#road)
1. [In a LIMS/cluster environment](#LIMS)

Developer resources
-------------------

### <a name="source">Source code</a>

The source code for the CellProfiler project is hosted in Git repositories administered by GitHub. The code can be checked out from these locations (specific instructions for each OS are found on separate wiki pages, listed to the right):

-   CellProfiler: <https://github.com/CellProfiler/CellProfiler/>
-   CellProfiler Analyst: <https://github.com/CellProfiler/CellProfiler-Analyst/>

Deprecated versions:

-   CellProfiler 1.0 (MATLAB, no longer under development): <https://github.com/CellProfiler/CellProfiler1.0>
-   CellProfiler Analyst 1.0 (Java 1.6, no longer under development); formerly located at https://svn.broadinstitute.org/CellProfiler/trunk/oldCPA/

### <a name="nightly">Nightly Builds</a>

We perform regular builds of our source code for both CellProfiler and CellProfiler Analyst. They are not as heavily vetted as our releases, but are available [here](http://cellprofiler.org/releases/).

### <a name="mail">Mailing Lists/Discussion</a>

In December 2015, we discontinued the use of the CP-dev mailing list. Please post and questions or comments to the [CellProfiler forum](http://forum.cellprofiler.org/) or to [Github](https://github.com/CellProfiler/CellProfiler/issues).

### <a name="release">Release notes</a>

Release note [summaries](https://github.com/CellProfiler/CellProfiler/wiki/CellProfiler-release-notes) and [detailed descriptions](https://github.com/CellProfiler/CellProfiler/wiki/CellProfiler-release-notes:-detailed) are available for each version of CellProfiler.

### <a name="bug">Bugs and Feature Requests</a>

Most users should use the [CellProfiler forum](http://forum.cellprofiler.org) to ask for help and report issues. We monitor the forum and may be able to help you find a workaround for the problem. If you have discovered a new bug, we will take care of filing a bug report on your behalf and include all necessary technical information.

The [issue tracker](https://github.com/CellProfiler/CellProfiler/issues) on Github is primarily for developer of CellProfiler and related software. For non-developers, please post questions with attachments on our [Forum](http://forum.cellprofiler.org/). Please attach sufficient information to reproduce the bug. For many bugs, it is appropriate to attach a CellProfiler pipeline and an image. Please see the [Posting Tips](http://forum.cellprofiler.org/t/before-posting-tips/2805) on our Forum for more information. 

### <a name="road">Roadmap</a>

The developer community contributes to a [Roadmap](https://github.com/CellProfiler/CellProfiler/wiki/CellProfiler-roadmap) for future development of CellProfiler.

### <a name="LIMS">In a LIMS/cluster environment</a>

[This page](Adapting-CellProfiler-to-a-LIMS-environment "wikilink") has a detailed discussion of issues and strategies involving integrating CellProfiler into a LIMS or cluster environment. The page also has a list and explanation of the CellProfiler command-line switches that are designed to be used in an integration.
