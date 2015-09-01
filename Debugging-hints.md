===Tests=== CellProfiler comes with an extensive suite of unit tests.
These tests can be run using
\[http://somethingaboutorange.com/mrl/projects/nose/0.11.3/ Nose\]. You
can install Nose using Python's \[http://pypi.python.org/pypi/setuptools
easy\_install\] (from Linux):

    sudo python -m easy_install nose

CellProfiler starts a Java VM in a separate thread and this thread stays
live after the VM is started. You need to shut it down after running
unit tests. You need to install our killjavabridge Nose plugin in order
to do this. Start a shell, change to the trunk/CellProfiler directory
from your checked-out source and type:

    python killjavabridge/setup.py install

to install the plugin. There are two ways to enable the plugin. You can
define an environment variable, "NOSE\_WITH\_KILL\_VM=1", or you can run
your nosetests like this (from the CellProfiler directory):

    nosetests --exe -m "(?:^)test_.*" --with-kill-vm

There are some tests that use images stored in the old SVN respository
(https://svn.broadinstitute.org/CellProfiler/trunk/TestImages and
ExampleImages). You can either checkout each of these directories to the
parent directory of your CellProfiler source or you can define the
environment variables, CP\_EXAMPLEIMAGES and CP\_TESTIMAGES to point to
their location elsewhere. Also, for testing the new FileUI branch, you
need not install killjavabridge and you should not specify the
--with-kill-vm switch to nose.

===Integrated development environment=== We use
\[http://www.wingware.com Wing\] as our Python IDE for developing
CellProfiler (others have had success with \[http://www.aptana.com/
Aptana Studio\]). If using a Mac, Wing runs as an X11 application; you
should use \[http://xquartz.macosforge.org/landing/ XQuartz\] vs. other
X-windows applications.

You can set Wing up to test CellProfiler as follows:

-   Make trunk/CellProfiler your project's directory (Project/Add
    Directory from the menu).
-   Open your project's properties (Project/Properties from the menu)
    \*\* Select the Environment tab \*\*\* Ask for a custom Python path
    and add trunk/CellProfiler to that path \*\*\* Change "Use inherited
    environment" to "Add to inherited environment" \*\*\* Add
    "NOSE\_WITH\_KILL\_VM=1" in the environment edit box \*\* Select the
    Testing tab \*\*\* Add "tests/test\_*" to the test file patterns
    *\*\* Select "Nose" as your default test framework
-   Open the "Testing" tool window (Window/New Tool Window/Testing from
    the menu if you can't see the Testing tab). You should see the full
    list of unit tests. You can run and debug tests from this window.

For WingIDE, you can easily install these
\[https://bitbucket.org/stj/pep8panel/wiki/Home PEP8\] and
\[http://bitbucket.org/stj/pyflakespanel/wiki/Home pyflakes\]
integration panels. \* If installing under Windows, open the .py file,
and adjust the run arguments for your Python installation.
