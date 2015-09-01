This page contains instructions on how to interface other software with
CellProfiler and CellProfiler Analyst.

=Knime=

\[http://www.knime.org/ Knime\] (from University of Konstanz) is a
modular data exploration platform that enables the user to visually
create data flows, selectively execute some or all analysis steps, and
later investigate the results through interactive views on data and
models.

==To use CellProfiler output (MySQL database) in Knime == ''Note: This
has only been tested with Mac OS X''

Download and install \[http://knime.org/download-desktop Knime Desktop\]
========================================================================

Download the \[http://www.mysql.com/downloads/connector/j/ MySQL driver\] and unzip it somewhere on your local machine. Note: it's easiest if you choose the 'Platform-independent zip file download, even if on Windows
========================================================================================================================================================================================================================

Launch Knime
============

In Knime -&gt; Preferences, open the settings for Knime-&gt;Database Driver
---------------------------------------------------------------------------

### Add a new driver file and point it to the MySQL driver .jar file you just unzipped. Click OK and exit Preferences

Add the Database Reader Node to your Project workspace
------------------------------------------------------

### Right-click and Configure Database Reader Node

### Choose Database Driver from dropdown as "com.mysql.jdbc.Driver" (others not tested)

### EnterDatabase URL, e.g., "jdbc:mysql://''YourHost'':''YourPort''/''YourDatabase''"

### Fill in MySQL username and password

### Need to fill in "SQL statement" to get the columns of data you want to work with, e.g. "SELECT ''COL'' FROM ''TABLE''"

### The Database Browser-&gt;Fetch Metadata button may help guide you to the database entries. Double-click entries to enter them into the SQL Statement field

\#\# You can now connect this node to other analysis nodes and access the database columns SELECTed above
---------------------------------------------------------------------------------------------------------
