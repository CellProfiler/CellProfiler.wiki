History of CellProfiler 2.0
---------------------------

In 2009, software engineers at the Imaging Platform at the Broad Institute began re-writing MATLAB-based CellProfiler 1.0 and created python-based CellProfiler 2.0, which was released in 2010. Our overall goals were:

-   **Backwards compatibility with MATLAB:** Create modules with the same functionality as CellProfiler 1.0. Load MATLAB pipeline files and output the same MATLAB measurement files, database files and Excel files as CellProfiler 1.0.
-   **Improved user interface:** Take advantage of Python to improve CellProfiler's user interface. Change the way module settings are displayed: only the relevant ones appear and, if the settings don't make sense, visual cues tell users what needs to be corrected. Create a test mode that lets you test out different settings.
-   **Speed improvements:** Improve the speed by using the mathematical libraries in Python (Numpy, Scipy) and compiler tools associated with Python.
-   **New algorithms:** Develop new thresholding methods and improve on some of CellProfiler 1.0's algorithms. Python plays a big part in this because of its strengths in array processing and its support for high-performance extensions.
-   **Interfaces to other imaging packages:** Build bridges between CellProfiler and other open-source imaging tools.
-   **Improved reliability:** Give CellProfiler a richer and more flexible internal structure and develop a test suite to continuously validate CellProfiler's functionality.
-   **Public development:** Open our SVN repository and accept contributed code from the community.
-   Further summary of the features of CP 2.0 upon release were listed [here](https://github.com/CellProfiler/CellProfiler/wiki/CellProfiler-release-notes:-detailed#bugs-fixed-in-version-11710-released-on-2012-02-27).

![](/CellProfiler/CellProfiler/wiki/images/leek-with-pony-300px.jpg)

Running MATLAB pipelines on CellProfiler 2.0
--------------------------------------------

CellProfiler 2.0 pipelines are backwards-compatible with CellProfiler 1.0 pipelines that have been saved with the latest released version of CellProfiler 1.0. Older pipelines should be loaded using the latest version of CellProfiler 1.0 and saved before loading in CellProfiler 2.0.

CellProfiler 2.0 pipelines cannot be opened using CellProfiler 1.0

Using custom MATLAB CellProfiler modules with CellProfiler 2.0
--------------------------------------------------------------

We no longer support modules written in MATLAB for CellProfiler 1.0. However, the MATLAB version of CellProfiler (CP 1.0) will always be available, and we will most likely continue to fix bugs in it. You also have the option of posting the MATLAB module to our "New CellProfiler 2.0 Modules" [forum board](http://forum.cellprofiler.org/t/new-modules-and-help-with-further-development/402) and we can take a look and see if it's readily integratable.
