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