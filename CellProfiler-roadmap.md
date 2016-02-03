Overview
--------

The CellProfiler developer community plots out its ideas and plans for future development here.

The roadmap is not intended to replace our detailed bug-tracking/feature request system, which is available via Github "Issues". Instead, our goal for the roadmap is to stay big-picture and prioritize plans.

# Table of Contents
1. [CellProfiler 2.1.2 Roadmap (~Sept 2015)](#2.1.2)
2. [CellProfiler 2.2 Roadmap (~Spring 2016)](#2.2)
3. [Strategy for including external developers](#strat)

<a name="2.1.2">CellProfiler 2.1.2 Roadmap (~Sept 2015)</a>
---------------------------------------

-   [Workspace viewer](#workspace-viewer): clean up current functionality, get add’l feedback at July coding day
-   auto-save pipelines
-   [BatchProfiler on imagewebrhel6 new features](#batchprofiler): tell it where plugins/ImageJ folder is; Broad-specific automatically extract the batch data file location straight from CP window (already a Github issue)

<a name="2.2">CellProfiler 2.2 Roadmap (~Spring 2016)</a>
---------------------------------------

-   [Incorporate yeast toolbox](#yeast) (2wk-1mo)
-   SaveImages / ExportTo\* to URL (3 wk)
-   Tiling/large format tissue images (2-3 mo, for the subset of work we want to prioritize)
-   Spectral / mega-multi channel (for instance mass-spec 50 antibody staining)
-   ilastik upgrade to recent version (and fix for Mac) (~6wk)
    -   Past idea: Work with Ilastik developers to come up with a way to automate CP's interaction with Ilastik via command line or some sort of client/server protocol. But Lee is pretty sure we don’t want to do it.
-   Build stuff
    -   Build of Ilastik 0.5 for Mac on Jenkins
    -   Docker or other VM-like methods for deployment
    -   Alternatives: <https://coreos.com/blog/rocket/>
-   Cloud CP: a solution for running an analysis on Amazon or similar, maybe from the CellProfiler UI

-   UI (3 mo): Replace current UI which is based on WX toolkit (WX support is dwindling, UI thread causes problems on Mac). Potential rewrite to a web-based interface. Integration of workspace viewer into UI/complete UI overhaul (how do figure windows update? Should workspace viewer be a “custom” figure window?). Create a cellprofiler-ui package similar to centrosome.
-   Detect regressions in execution times for pipelines
-   Additional cell tracking algorithms (e.g., from ISBI Grand Challenge)
-   Rotational alignment
-   Novel microscopy types: algorithms and workflow support (Super-resolution and single-molecule imaging)
-   BISQUE interface
-   OMERO (enhance existing interface)
-   KNIME (enhance existing interface)
-   Scripting module: A module allowing the user to plug in his own code. This would add tremendous flexibility, it is a feature in KNIME we love. Whenever the software does not have the functionality we want, we plonk in a R/Python node and write the code in there. You just have to handle how the data is passed and how it has to be passed back. (via Marc Bickle)
-   Segmentation additions/improvements: template matching (in which a particular shape of interest is specified) as well as active contours, level sets, and graph cuts
-   Tracer: make it work on a Mac, add a bunch of features
-   Full support for overlapping objects
-   MATLAB integration
-   Support for using a non-MySQL database or revised schema - inspired by the Janssen project: Writing large numeric matrices to MySQL is not great for profiling. We create a local cache of the data on the filesystem and work out of that.
  -   Make Measurements backing-store use CellH5
  -   HDF5
  -   SciDB - <http://www.paradigm4.com/technology/multidimensional-array-clustering/>
  -   RDF
-   Create a bioimaging community site describing interfaces
-   MicroManager interface
-   Metadata from images (via Bio-Formats), might help for profiling
-   Profiling Toolbox? i.e. make it easy for users to set up a profiling workflow
-   Modules should specify schema for measurements. Currently, we need to infer the schema from the feature names.
-   Neurons analysis additions/toolbox
    -   interface with Vaa3d (to use their measurement code, for example), etc?
    -   There is a hackathon here at Broad in November

-   external contributions (Threshold Adjacency Statistics)

-   Edit objects manually connect to ilastik: create w new, intuitive interface for pixel-based machine learning: threshold the foreground, ask the user to correct errors, and iteratively train an ilastik classifier. This will reduce the time required to develop an analysis pipeline and improve the final result vs. the current ilastik-CellProfiler interface.

`       * possibly input ilastik’s objects/prob maps rather than classifiers`
`       * Consider `[`http://caffe.berkeleyvision.org/`](http://caffe.berkeleyvision.org/)` as one option for doing learning-based segmentation`

Smaller UI tasks:

-   Simple/advanced modes
-   Interactive thresholding settings, like real-time sliders
-   Better (ok, any) viewing of multi-plane images
-   3D (Marc Bickle requests it) (2 mo)
-   File output: Take similar approach for Export modules as for Input modules. **Plan:** In parallel manner to the refashioning of the Load modules, the Export modules (to spreadsheet, database, etc) should be combined into one and placed at the end of the pipeline, replacing the default output folder in the process. SaveImages probably needs similar attention.

        -   UI lets user composite images and objects (e.g. DNA channel is blue, Actin is red, display nucleus and cell object outlines)
    -   **Option 2**
        -   The panel currently known as the settings panel has two tabs: left = Settings; right = Results
        -   The results tab shows, for the selected module, what is currently the contents of the module display window.
        -   Users can switch between the two tabs or can pop one out (most likely, the results tab), which would give the functionality described in Option 1 above.
        -   Individual modules' results windows should be undockable as well, so users can view the results of two different modules side by side.

<a name="strat">Strategy for including external developers</a>
------------------------------------------

-   Host in-person developer's conferences/hackathons periodically to help guide outside developers and incorporate their feedback into the local team's plans. Invite cp-dev and cpa-dev mailing lists and people from key sites like ETH, EMBL, UToronto, etc. Locations: often at the Broad Institute (Cambridge, MA, USA), but definitely hold some in Europe. Frequency: perhaps every 6 months
-   **Proposed plans for enabling external developers to contribute to the CellProfiler project**
    -   Underlying philosophy: The CellProfiler project is currently largely developed at the Imaging Platform. We would like to encourage more contributions from the community while maintaining CellProfiler's high quality, and without creating a maintenance nightmare.
    -   The official version of CellProfiler will be managed by the Imaging Platform team. This ensures that the official version of CellProfiler for release is maintained at very high quality, keeping maintenance to a manageable level, which is an important constraint for the project. Changes to this main version are accepted as follows:
    -   Relatively small changes (bug fixes, patches, changes to a particular module, etc):
        -   Lee, other Imaging Platform members and a few other people in the outside CP community have direct access to commit changes. All are required to submit unit tests for their code.
        -   Those without permissions to commit directly, or wanting to submit code without unit tests can open a Pull Request on github or submit patches by email to cp-dev, for us to assess, create unit tests, and commit.
        -   Pull requests should be accepted rapidly for obvious bugs and less rapidly when it's not clear that there actually is a bug. Any bug fix for something that's definitely a bug and accompanied by a regression test should be accepted almost instantaneously.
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

