This page contains instructions on how to interface other software with CellProfiler and CellProfiler Analyst. Many other interfaces are described on [CellProfiler's main website](http://cellprofiler.org/interfaces.shtml).

ImageJ
=====
See our [[RunImageJMacro|RunImageJMacro]] page or the CellProfiler 2 [[ImageJ|ImageJ-2.0-scripting]] page.

OMERO
=====
See our [[OMERO|OMERO: Accessing images from CellProfiler]] page.

ilastik
=====
See our [[ilastik|How-to-use-Pixel-Classification-in-CellProfiler]] page.

Knime
=====

[Knime](http://www.knime.org/) (from University of Konstanz) is a modular data exploration platform that enables the user to visually create data flows, selectively execute some or all analysis steps, and later investigate the results through interactive views on data and models.

To use CellProfiler output (MySQL database) in Knime
----------------------------------------------------

*Note: This has only been tested with Mac OS X*

1.  Download and install [Knime Desktop](https://www.knime.org/downloads/overview)
2.  Download the [MySQL driver](http://www.mysql.com/downloads/connector/j/) and unzip it somewhere on your local machine. Note: it's easiest if you choose the 'Platform-independent zip file download, even if on Windows
3.  Launch Knime
    1.  In Knime -&gt; Preferences, open the settings for Knime-&gt;Database Driver
        1.  Add a new driver file and point it to the MySQL driver .jar file you just unzipped. Click OK and exit Preferences

    2.  Add the Database Reader Node to your Project workspace
        1.  Right-click and Configure Database Reader Node
        2.  Choose Database Driver from dropdown as "com.mysql.jdbc.Driver" (others not tested)
        3.  EnterDatabase URL, e.g., "jdbc:mysql://*YourHost*:*YourPort*/*YourDatabase*"
        4.  Fill in MySQL username and password
        5.  Need to fill in "SQL statement" to get the columns of data you want to work with, e.g. "SELECT *COL* FROM *TABLE*"
        6.  The Database Browser-&gt;Fetch Metadata button may help guide you to the database entries. Double-click entries to enter them into the SQL Statement field

    3.  You can now connect this node to other analysis nodes and access the database columns SELECTed above

------------------------------------------------------------------------