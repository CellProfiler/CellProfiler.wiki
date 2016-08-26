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