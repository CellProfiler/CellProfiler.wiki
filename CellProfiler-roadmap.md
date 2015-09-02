Overview
--------

The CellProfiler developer community plots out its ideas and plans for future development here.

The roadmap is not intended to replace our detailed bug-tracking/feature request system, which is available via Github "Issues". Instead, our goal for the roadmap is to stay big-picture and prioritize plans.

CellProfiler 2.1.2 Roadmap (~Sept 2015)
---------------------------------------

-   Workspace viewer: clean up current functionality, get add’l feedback at July coding day
-   auto-save pipelines
-   BatchProfiler on imagewebrhel6 new features: tell it where plugins/ImageJ folder is; Broad-specific automatically extract the batch data file location straight from CP window (already a Github issue)
-   QC: run HT project on it, ensure results match old version (Shantanu)

Lee’s issues to fix for 2.1.2:

<https://github.com/CellProfiler/CellProfiler/issues/1381> <https://github.com/CellProfiler/CellProfiler/issues/1162> (test on ours)

Lee’s issues to consider for 2.1.2:

<https://github.com/CellProfiler/CellProfiler/issues/1283> <https://github.com/CellProfiler/CellProfiler/issues/1276> <https://github.com/CellProfiler/CellProfiler/issues/1182> <https://github.com/CellProfiler/CellProfiler/issues/1169> <https://github.com/CellProfiler/CellProfiler/issues/1158> which solves 1156 <https://github.com/CellProfiler/CellProfiler/issues/1131>

CellProfiler 2.2 Roadmap (~Spring 2016)
---------------------------------------

-   Incorporate yeast toolbox (2wk-1mo)
-   SaveImages / ExportTo\* to URL (3 wk): needs by September, for Tom Green
-   Tiling/large format tissue images (2-3 mo, for the subset of work we want to prioritize)

Awaiting new software engineer
------------------------------

(some items might be done for 2.2, but it won’t be Lee):

-   ilastik upgrade to recent version (and fix for Mac) (~6wk)
    -   Past idea: Work with Ilastik developers to come up with a way to automate CP's interaction with Ilastik via command line or some sort of client/server protocol. But Lee is pretty sure we don’t want to do it.
-   Build stuff (3 mo)
    -   Build of CP dependencies for Mac on Jenkins
    -   Build of CP dependencies for PC on Jenkins
    -   Docker or other VM-like methods for deployment
    -   Alternatives: <https://coreos.com/blog/rocket/>
-   UI (3 mo): Decide on a plan for making the UI decisions needed to avoid the impending death of CP on the Mac, taking into account the opportunities for redesign. Potential rewrite to a web-based interface. Integration of workspace viewer into UI/complete UI overhaul (how do figure windows update? Should workspace viewer be a “custom” figure window?)
-   Bioformats (and Java) do not play well with WX on Mac - Implement the ui as something besides WX (Java / Swing or web interface)
-   Mac 64-bit build
-   Detect regressions in execution times for pipelines
-   Investigate making CellProfiler more of a python+prereqs shell (infrequently updated) with an updatable set of python scripts (easily updatable).

Future, unscheduled (random order)
----------------------------------

-   Additional cell tracking algorithms (e.g., from ISBI Grand Challenge)
-   Novel microscopy types: algorithms and workflow support (Super-resolution and single-molecule imaging)
-   BISQUE interface
-   OMERO (enhance existing interface)
-   KNIME (enhance existing interface)
-   A module allowing the user to plug in his own code. This would add tremendous flexibility, it is a feature in KNIME we love. Whenever the software does not have the functionality we want, we plonk in a R/Python node and write the code in there. You just have to handle how the data is passed and how it has to be passed back. (via Marc Bickle)
-   Segmentation additions/improvements: template matching (in which a particular shape of interest is specified) as well as active contours, level sets, and graph cuts
-   Tracer: make it work on a Mac, add a bunch of features
-   Full support for overlapping objects
-   MATLAB integration
-   Support for using a non-MySQL database - inspired by the Janssen project: Writing large numeric matrices to MySQL is not great for profiling. We create a local cache of the data on the filesystem and work out of that.
-   Cell H5
-   HDF5
-   SciDB - <http://www.paradigm4.com/technology/multidimensional-array-clustering/>
-   Check CP crash reports for patterns
-   Create a bioimaging community site describing interfaces
-   MicroManager interface
-   Metadata from images (via Bio-Formats), might help for profiling
-   RDF
-   Profiling Toolbox? i.e. make it easy for users to set up a profiling workflow
-   Neurons analysis additions/toolbox
    -   interface with Vaa3d (to use their measurement code, for example), etc?
    -   There is a hackathon here at Broad in November

external contributions (Threshold Adjacency Statistics)

-   Edit objects manually connect to ilastik: create w new, intuitive interface for pixel-based machine learning: threshold the foreground, ask the user to correct errors, and iteratively train an ilastik classifier. This will reduce the time required to develop an analysis pipeline and improve the final result vs. the current ilastik-CellProfiler interface.

`       * possibly input ilastik’s objects/prob maps rather than classifiers`
`       * Consider `[`http://caffe.berkeleyvision.org/`](http://caffe.berkeleyvision.org/)` as one option for doing learning-based segmentation`

UI:

-   Simple/advanced modes
-   Interactive thresholding settings, like real-time sliders
-   File output (needs cleaning up because the interface is a bit weird now)
-   Better (ok, any) viewing of multi-plane images
-   3D (Marc Bickle requests it) (2 mo)
-   Cloud CP (1 wk \* just make Amazon instance available to others: Vebjorn ran jobs there already so it works; make it available for tutorials, for ppl who need Windows-based functions vs Mac)

<!-- -->

-   Large-format images
    -   Looking toward the future, images can be processed in tiles that are loaded from HDF5 or from image formats such as TIFF. This makes it possible to process images of arbitrary size.
-   Package and library upgrades
    -   Ilastik - upgrade to Ilastik 1.0 / assess impact of incompatibility with 0.5
-   Take similar approach for Export modules as for Input modules. **Plan:** In parallel manner to the refashioning of the Load modules, the Export modules (to spreadsheet, database, etc) should be combined into one and placed at the end of the pipeline, replacing the default output folder in the process. SaveImages probably needs similar attention.

<!-- -->

-   Need a more sensible visual model for module output display
    -   Don't use matplotlib to display images, it's too slow and eats too much memory
    -   Two use cases:
        1.  User wants to see 2 windows side-by-side for comparison
        2.  User wants to merge all displays into one UI
    -   **Option 1**
        -   User picks images and objects to watch as pipeline progresses
        -   Rather than opening multiple display windows, just one is opened with the ability to navigate to different steps and outputs of the pipeline.
              
            [Display\_window\_mockup.png](Display_window_mockup.png "wikilink")

        -   UI lets user composite images and objects (e.g. DNA channel is blue, Actin is red, display nucleus and cell object outlines)
    -   **Option 2**
        -   The panel currently known as the settings panel has two tabs: left = Settings; right = Results
        -   The results tab shows, for the selected module, what is currently the contents of the module display window.
        -   Users can switch between the two tabs or can pop one out (most likely, the results tab), which would give the functionality described in Option 1 above.
        -   Individual modules' results windows should be undockable as well, so users can view the results of two different modules side by side.
-   Various issues in this [document](https://docs.google.com/document/d/1ed7kdI8L1RWWp8yrYSD0lOmK-NBiVUOB_9AUQT3SWI0/edit?hl=en_US#) might be considered. The bottom became something of a dumping ground for future changes.

Strategy for including external developers
------------------------------------------

-   Host in-person developer's conferences/hackathons periodically to help guide outside developers and incorporate their feedback into the local team's plans. Invite cp-dev and cpa-dev mailing lists and people from key sites like ETH, EMBL, UToronto, etc. Locations: often at the Broad Institute (Cambridge, MA, USA), but definitely hold some in Europe. Frequency: perhaps every 6 months
-   **Proposed plans for enabling external developers to contribute to the CellProfiler project**
    -   Underlying philosophy: The CellProfiler project is currently largely developed at the Imaging Platform. We would like to encourage more contributions from the community while maintaining CellProfiler's high quality, and without creating a maintenance nightmare.
    -   The official version of CellProfiler will be managed by the Imaging Platform team. This ensures that the official version of CellProfiler for release is maintained at very high quality, keeping maintenance to a manageable level, which is an important constraint for the project. Changes to this main version are accepted as follows:
    -   Relatively small changes (bug fixes, patches, changes to a particular module, etc):
        -   Lee, other Imaging Platform members and a few other people in the outside CP community have direct access to commit changes. All are required to submit unit tests for their code.
        -   Those without permissions to commit directly, or wanting to submit code without unit tests can open a Pull Request on github or submit patches by email to cp-dev, for us to assess, create unit tests, and commit.
        -   Pull requests should be accepted rapidly for obvious bugs and less rapidly when it's not clear that there actually is a bug. Any bug fix for something that's definitely a bug and accompanied by a regression test should be accepted almost instantaneously.

<!-- -->

-   -   Relatively extensive changes (e.g., that require changes in multiple places in the code)
        -   Developers can create a branch to implement and test their changes. When stable, the developer can request that we assess it prior to merging back into the main version.
        -   To prevent branches from becoming unmerge-able:
            -   The developer should keep their branch current by pulling changes from the main project.
            -   Prior to embarking on a branch, the developer should coordinate in advance the direction they are planning as well as technical details of their plan, to ensure that the plans are not inherently incompatible with the planned directions for CellProfiler.
            -   Each branch should have as small, constrained a goal as possible (as opposed to a branch that contains multiple massive changes). This will ease the ability and likelihood that the branches will eventually be successfully merged back into the project.
        -   New modules added to the main release of CellProfiler (by placement in cellprofiler/modules) may be accepted after review and should be accompanied by unit tests, but acceptance of new modules is exceedingly rare since more often new functionality is added as options to existing modules.
        -   New features:
            -   Hannes Pretorius' sampling code is an example of a new feature which was quickly integrated. He was careful to make a minimum of assumptions about the code base and made sure his code touched the code base at very few points.
            -   Any feature that changes analysis results for existing pipelines has to be compelling to be considered for inclusion.
            -   Changes to existing modules:
                -   Changes that make outstanding improvements, but don't have documentation, don't provide for backwards compatibility for pipeline files, or don't have unit tests will need the CellProfiler development team to do some work before being merged.
                -   Changes that make outstanding improvements and do have tests and backwards compatibility would be accepted after minimal review
                -   Changes that add new functionality of questionable value need to be reviewed by the group - developers should consider whether a plugin module could be submitted instead
            -   Changes to CellProfiler internals
                -   The architecture should be discussed on cellprofiler-dev.
                -   The developer should consider alternative ways to solve the problem. For instance, if someone wants to integrate a connection to a LIMS, s/he should consider ways to run CellProfiler as a process instead.
                -   Changes should not cause new failures or regressions in CellProfiler operation.
                -   We should let people add a new morphology function, filter, or imaging technique to the cellprofiler.cpmath module with a quick review or almost no review if test code is included. We should encourage people to add new functions to modules like "Morph" or "Smooth".
        -   Nice people:
            -   Write unit tests, make high quality build scripts, or contribute thoughtful, high-quality changes. They should get commit privileges quickly.
            -   People who write plugin modules deserve attention and encouragement. They should get commit privileges and write access to the Wiki to document their work.

