The CellProfiler development team maintains three CruiseControl
installations, one to build and test our Macintosh .dmg, one to build
and test the 32-bit Windows version and one to build and test the 64-bit
Windows version. Each instance of CruiseControl monitors our git
repository for changes, checks out CellProfiler after any change, runs
our unit tests and, if the tests pass, publish the results. The builds
''have'' passed our tests, but ''have not'' been run through our nightly
build test which runs all of our example pipelines and checks the
results against a gold standard. We analyze these results fairly
thoroughly before a release; we might add a measurement to a module
which requires updating the standard and validating the measurements
produced by each pipeline. So, although we have some degree of
confidence in our trunk builds, they are not at the same standard of
quality as our releases.

Also, keep in mind that saving a pipeline with the latest build version
means that it will probably not be backward-compatible with the previous
release. That means if you choose to revert CellProfiler back to the
release version available from our website, your new pipeline may
display setting errors when you try to load it. However, pipelines
created/saved with a trunk build should be forward-compatible with
future releases.

We also have a CruiseControl installation for CellProfiler Analyst, one
to build the Macintosh .dmg, another to build the 32-bit Windows
version. No tests exist for either of these builds.

Given the above caveats, along with the standard ones in our copyright
notices, here is the link to our trunk build download page: \*
\[http://www.cellprofiler.org/cgi-bin/trunk\_build.cgi Trunk builds for
CellProfiler\] \*
\[http://www.cellprofiler.org/cgi-bin/trunk\_build\_cpa.cgi Trunk builds
for CellProfiler Analyst\]
