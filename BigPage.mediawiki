## Overview

The CellProfiler developer community plots out its ideas and plans for future
development here.

The roadmap is not intended to replace our detailed bug-tracking/feature
request system (which is unfortunately not currently visible to the public;
see &quot;Project improvements&quot; below). Instead, our goal for the roadmap
is to stay big-picture and prioritize plans.

''For Imaging Platform members, see also the [http://dev.broadinstitute.org/im
aging/privatewiki/index.php/2008_09_01_CellProfiler_Software_grant_%28Imaging_
Platform%29#Workplan workplan] specific to aims of the CellProfiler software
grant. ''

## Project improvements

#### '''Problem:''' CellProfiler's developer community lacks good mechanisms
for input and contributions

  * '''Plans ''(mostly settled)'':'''
    * Encourage people to write and distribute modules ''(any suggestions for how?)''
    * Create a public repository for contributed modules and pipelines (TODO: Peggy Anthony)
      * We will use Drupal, linked from cp.org
      * As modules become popular, vet them, and include them in the main distribution of CellProfiler
      * As pipelines become popular, include them as example pipelines on cellprofiler.org
    * Host in-person developer's conferences periodically to help guide outside developers and incorporate their feedback into the local team's plans. 
      * First session (for planning): CellProfiler planning session Monday, November 21, 2011 at the Broad Institute in Cambridge, MA, USA (the cellprofiler-dev email list has been invited)
      * Future session (hackathon): Invite cp-dev and cpa-dev mailing lists, hopefully bring in Ray, and people from ETH, EMBL, UToronto, etc
      * Locations: often at the Broad Institute (Cambridge, MA, USA), but definitely hold some in Europe
      * Frequency: perhaps every 6 months at first
    * Update content of Developer's wiki (Anne, Kate, and Mark are working on this, to bring it up to date)
    * Move Developer's wiki to github's wiki. This makes it possible to unify contributor management and wiki access, vs. managing two separate logins. It would also give us the ability to edit wiki pages offline and resolve conflicts, via a git repository. (TODO: Peggy Anthony will remove redirects in current Dev wiki and Ray will transfer everything)
    * Open bug-tracking to outsiders by importing current Jira system to github's issue tracker. This solves [https://jira.broadinstitute.org/browse/IMG-9 IMG-9]. TODO: Ray will write scripts to import current JIRAs into github ([http://develop.github.com/p/issues.html Issues API]).
  * '''Proposed plans for enabling external developers to contribute to the CellProfiler project'''
    * Underlying philosophy: The CellProfiler project is currently largely developed at the Imaging Platform, missing out on the opportunity to leverage helpful work from a larger community of developers, and to meet the needs of a larger user community represented by this diversity. Still, we want CellProfiler to be high quality and our experience so far is that people implement features for CellProfiler without investing the effort to check that they work properly and to write sufficient tests for them. We want to support the developer community without it draining too much time nor creating a maintenance nightmare.
    * The official version of CellProfiler will be managed by the Imaging Platform team. This ensures that the official version of CellProfiler for release is maintained at very high quality, keeping maintenance to a manageable level, which is an important constraint for the project. Changes to this main version are accepted as follows:
    * Relatively small changes (bug fixes, patches, changes to a particular module, etc):
      * Lee, other Imaging Platform members and a few other people in the outside CP community have direct access to commit changes to this version. All are required to submit unit tests for their code.
      * Those without permissions to commit directly, or wanting to submit code without unit tests can submit patches by email to cp-dev, for Lee to assess, create unit tests, and commit 
    * Relatively extensive changes (e.g., that require changes in multiple places in the code)
      * Developers can create a branch to implement and test their changes. When stable, the developer can request that Lee assess it prior to merging back into the main version. 
      * To prevent branches from becoming permanently forked from the project:
        * The developer should keep their branch current by pulling changes from the main project
        * Prior to embarking on a branch, the developer should coordinate in advance the direction they are planning as well as technical details of their plan, to ensure that the plans are not inherently incompatible with the planned directions for CellProfiler (through CellProfiler hackathons, informal visits with Lee, or via the cellprofiler-dev mailing list)
        * Each branch should have as small, constrained a goal as possible (as opposed to a branch that contains multiple massive changes). This will ease the ability and likelihood that the branches will eventually be successfully merged back into the project.
  * Vebjorn's comments:
    * This is what I initially understood alternative #1 to be. Is it accurate to say that the difference between alternatives #1 and #3 is the size of the group that can commit to the core branch? (In #1, it's a large group consisting of most people who contribute to CP with some regularity, in #3 it's Lee and his most trusted lieutenants.) If so, then:
      * Alternative #3 is essentially the github model: easy for people outside the core group to branch and add their improvements in the own branch, keep the branch alive, and ask for it to be merged. And #1 is the CVS/SVN model, where merging from other repositories and branches is so painful that it's easier to let a bunch of people commit to the trunk and fix any problems later. I suppose #2 is the world before version control, where people email patches to the maintainer?
      * I like #3.
  * Ray's comments:
    * If we replace &quot;email to cp-dev&quot; with &quot;open a pull request on github&quot; (or send a patch to cp-dev in git format, if they prefer), this is the github model. Lee + lieutenants have write access to the github repo.
    * Question: does this still use the three-branch model (release/stable/dev), or are we trying to stick to a single branch of development with less sweeping changes?
      * (Lee) In general, I like having release branches for releases and patches to releases and a main branch which is stable. With the GIT model, extensive development could happen in a cloned repository or on a branch - I wouldn't want in any way to imply that the branch was usable and I think that stable/dev implies that the dev branch is somewhat useable. I'm in favor of having one main stable development branch (hope that is not a contradiction), one branch per release, and development that is not stable done in a cloned repository or a branch whose name makes it clear that it is completely unsupported.
        * Ray says: This sounds a lot like GitHub's (the company's) workflow: [http://scottchacon.com/2011/08/31/github-flow.html]. I'm good with that.
  * Lee's comments
    * I want to set people's expectations
      * New modules should NOT be added to CellProfiler/cellprofiler/modules/plugins: they should be submitted to the Drupal repository (with minimal review).
      * New modules added to CellProfiler/cellprofiler/modules would be accepted after review and would have to be accompanied by unit tests, but acceptance of new modules is exceedingly rare since most often new functionality is added as options in existing modules.
        * I think the process would be to Jira a pull request and then I would handle the Jira as I would others
          * Ray asks: When you say &quot;Jira&quot; do you mean the actual Jira at the Broad? Or can we use the pull requests at github to handle enhancements and proposed bugfixes, and bug reports for handling enhancement requests and bug reports? Jira is a less-good choice for many reasons. Same question for the next bullet.
          * Lee answers: sorry - we should replace Jira with that's open to viewing at the least. It's a balancing act:
            * users who file accurate bug reports to clear problems should be able to do that easily (see just about any Jira filed by Mark)
            * we don't want the bug tracking system to be used to answer questions that should be addressed in the forum. Example of what I don't want: [http://drupal.org/node/1326056] [http://drupal.org/node/1232146] [http://drupal.org/node/1325890] [http://drupal.org/node/569244]
              * Ray says: I think the multiple chain of: (using cellprofiler, knowing the website, finding the source at github, creating an account, opening an issue) should filter out most of these. I think you might have to trust your lieutenants to filter out this sort of thing.
                * Ray also says: almost all bugs seem to come in through the forum.
              * Rays says: Speaking of lieutenants, I think we need an '''open''' and simple bug tracker, so you can actually have trusted lieutenants do some of the work of dealing with bugs and pull requests (classifying, filtering, closing). Jira is not simple, nor particularly open (even when exposed to the world, unlike the Broad's tracker, it's too baroque to be truly open, I think).
              * Ray finally adds: I think we should be open to multiple flows of bugs and patches:
                * bug report leads to pull request leads to an enhancement request targeted to the particular pull request / branch to add tests, fix up code, etc.
                * pull requests lead to new named branches with additional bug reports for fixing up parts of that branch lead to future pull requests.
                * I think separating the two ideas (bug report = problem or request for enhancement, pull request = code to address problem or enhance code) can be useful.
      * Bug fixes would be Jira'ed and a pull request would be accepted rapidly for clear bugs and less rapidly if it wasn't clear that there was a bug. Any bug fix accompanied by a regression test would be accepted almost instantaneously for a clear bug
      * New features
        * Hannes's sampling code is an example of a new feature which I quickly integrated. He was careful to make a minimum of assumptions about the code base and made sure his code touched the code base at very few points. I would be more likely to pull that sort of request.
        * Any feature that changes analysis results for existing pipelines has to be compelling to be considered for inclusion
        * Changes to existing modules
          * Changes that make outstanding improvements, but don't have documentation, provide for backwards compatibility for pipeline files or have unit tests will have to be Jira'ed so that I can do the necessary work
          * Changes that make outstanding improvements and do have tests and backwards compatibility would be accepted after minimal review
          * Changes that add new functionality of questionable value need to be reviewed by the group - developers should consider whether a plugin module could be submitted
        * Changes to CellProfiler internals
          * The architecture should be discussed by the group
          * The developer should consider alternative ways to solve the problem. For instance, if someone wants to integrate a connection to a LIMS, s/he should consider ways to run CellProfiler as a process instead.
          * Changes should not cause regressions in CellProfiler operation
          * We should let people add a new morphology function, filter or imaging technique to the code base with a quick review or almost no review if test code is included. We should encourage people to add new functions to modules like &quot;Morph&quot; or to integrate more extensive techniques into plugin modules
      * Nice people
        * Writing unit tests, making high quality build scripts or contributing thoughtful, high-quality changes should get you commit privileges quickly
        * People who write plugin modules deserve attention and encouragement. They should get checkin privileges and write access to the Wiki to document their work.
    * '''To decide''': decide between SVN and Github (and/or hybrid/mirror approaches)
      * Ray says: I would argue for git/github. It's a much better approach: git and github are very oriented towards attracting new developers and making it easy to contribute, creating branches for new features and pulling those changes back in is much easier, git is much faster and allows one to work offline (with full history, commits, switching between branches). It also gives us a lot more flexibility for adding external lieutenants to the project.
        * For similar reasons, I would argue for using the github issue tracker. It's not perfect, but I don't think it's worse than Jira.
        * We shouldn't try to mirror to SVN, as it's a pain and loses history from merges.
        * We should use release branches and &quot;master&quot; for stable development in the github/CellProfiler/CellProfiler repository. github provides SVN access [https://github.com/blog/626-announcing-svn-support],[https://github.com/blog/644-subversion-write-support] though it's still a bit limited and perhaps possibly confusing to the git history.
          * I also like the idea of using CruiseControl or Jenkins to run the unit tests on every named branch in the repository, as github (the company) does in their workflow.

## Infrastructure improvements

#### '''Problem:''' CellProfiler cannot handle very large analysis runs,
except for on a cluster. The memory usage for the measurements structure is
too high.

(Secondarily, MAT-format is a poor choice, because there is poor support
outside of Matlab.)

  * '''Plan:'''
    * Change the data output format to an on-disk store
      * '''To decide:''' HDF5 vs. sqlite vs. &lt;strike&gt;Matlab&lt;/strike&gt; vs. ImageRail/SDCubes vs. ?
        * Mark: SciLab/Octave? (ref. user suggestion [http://cellprofiler.org/forum/viewtopic.php?f=14&amp;t=1328#p5528 here])
      * '''Decided: 2011_11_22:'''
        * Stay with current HDF5 based format, with index+data arrays.
        * If ISAC standard comes up with something better, we can move to that. Lee will stay involved in the ISAC process.
        * If future HDF5 (HDF6?) has some sort of sparse/masked array type, we could move to a 2D data format indexed by imagenumber/objectnumber.
        * We will leave in .MAT as an output format.
      * This Problem/Plan is intricately linked to the UI improvements under consideration, so they have to be considered together.
      * This is a high priority for Lee.

#### '''Problem:''' CellProfiler is slower in non-cluster mode than it should
be.

Multicore machines support much greater computational throughput than we take
advantage of with the current single-computational-thread CP. Many of our
users have access to powerful desktop machines, but not to a cluster. In
addition, these users probably have access to a number of powerful desktop
computers, within their lab. Note that this is not a high priority for the
Broad environment. Note also that separating the GUI from the processing would
more readily enable power users to use CP modules as a library (see
cellprofiler-dev email from Roy Wollman 10-27)

  * '''Options:'''
    * Speed improvements - multiple approaches: multithreaded, multiprocessing, cluster, distributed processing
      * Costs/benefits of:
        * Multithreading (see below, the section on responsiveness)
          * Multithreading is logically breaking and executing a single job on the same processor simultaneously with the results being combined at the end of processing; the processor multitasks by switching between threads.
          * Cost: complexity
          * Benefit: easier to debug than multiprocessing
          * Cost: GIL makes it difficult to get full benefit of multiple cores.
        * Multiprocessing
          * Multiprocessing is running several jobs at the same time, one per processor
          * Benefit: close to N times faster on N cores (assuming fast reading of images)
          * Cost: complexity
            * Need to have a mechanism to manage failure in managed processes.
          * Cost: probably want to use something like 0MQ for communication, so we have a new dependency.
          * Cost: difficult to debug subprocesses, unless we do some special hacking to manage stdin/stdout/stderr. Lee: If we structure this right, all code could be executed in-proc with a switch. Alternatively, you could start the debugger on the server process and debug there. There are some benefits here - imagine being able to package a &quot;bad&quot; example and consistently replay it into the server.
          * Benefit: easy to separate bioformats into its own process.
          * Benefit: 64-bit processing on Mac, while still using 32-bit wxpython for GUI.
        * Cluster processing
          * Cluster processing is (generally) carefully managed and scheduled jobs running on a large, homogenous set of computers. (contrast Distributed processing)
        * Distributed processing
          * Distributed processing is taking advantage of a heterogenous set of computers as they become available, often via using idle desktop machines. (contrast Cluster processing)
          * Unify website's distributed computing model with desktop model
          * Address issues of fault-tolerance
          * : Ray's thought: circular job queue, jobs removed when results are returned. Requires careful error catching and reporting to make sure failing jobs don't circulate indefinitely.
  * 'Proposed solution' The following is the solution proposed at the 2001_11_20 meeting.

MISSING FILE: File:Multiprocessing board.JPG

** Use cases *** 32-bit Mac GUI, 64-bit executable, can't run Java AWT in same process as WX *** Interactive pipeline execution **** Modules can have an interactive user-interface component *** Pipeline with grouping and aggregation **** Modules need the input of all images in a group to produce a single aggregate output **** Modules need all measurements in a group before performing a final analysis *** 8-core desktop machine processing a pipeline at microscope acquisition speed *** Informal distributed processing using spare cycles of desktop computers *** Cluster image processing *** Worker machines do not use the same file namespace as the UI process for multiprocessing *** ImageJ plugin execution ** Requirements inferred from use cases *** UI must be in a separate process from pipeline execution **** 32-bit Mac GUI, 64-bit executable **** multiprocessing *** Images must be servable from the UI machine **** UI machine is in different file namespace / filesystem is inaccessible *** ImageJ in separate process **** can't run Java AWT in same process as WX ** Plan *** UI process **** in charge of displaying and editing pipeline **** in charge of dispatching image sets for execution *** Worker process **** responsible for executing pipeline *** Bioformats webserver **** image request - decode URL, fetch file, return image format binary blob (e.g. 16-bit .png) **** metadata request - turn metadata into XML and transmit **** image save request - write file as directed by URL *** ImageJ server *** Pipeline execution wire protocol **** UI packages pipeline + URL measurements in an HDF5-encoded binary, **** UI send the binary to the worker process with instructions: ***** Am I in test mode? (if so, UI communicates with a single worker which holds onto pipeline state) ***** What modules to execute if I am in test mode. ***** What modules will have display windows. **** Worker runs the pipeline, possibly holding onto its state if in test mode ***** For modules with display windows, pickle the contents of display_data ****** Only things allowed are numpy arrays and simple objects like primitive types, dictionaries, lists and tuples ****** Pickled contents get sent to UI with some message identifier that tells the UI which module displays the data ****** the module &quot;display&quot; method is run using the pickled data ****** requires rewriting many modules' display() methods ***** Interactive modules can pickle some data into a blob from within the worker process. The worker process sends the blob to the UI which runs the module's &quot;run_interactive&quot; method which returns data that can be used by the worker process (which continues when it gets the message back)**

#### '''Problem:''' UI unresponsive during processing

  * '''Plan:''' Improve CellProfiler pipeline threading model
    * GUI thread / pipeline thread / message passing using GUI events

#### '''Problem:''' The build process for CellProfiler is problematic in some
ways and for some platforms.

This issue is quite separable from the rest of the items on our list, so easy
to divide up the work.

  * '''Plan:'''
    * Mac 64-bit build
    * Linux build (Student at WNEU is working on this)
    * Run Cruise Control as a service in the Mac and PC platforms so that it starts if computers are rebooted
    * Detect regressions in execution times for pipelines
      * RPM
      * Cruise control on Linux
    * '''Decided 2011_11_22''':
      * Investigate Hudson/Jenkins for testing, which might have better git integration.
      * Investigate making CellProfiler more of a python+prereqs shell (infrequently updated) with an updatable set of python scripts (easily updatable).

#### '''Problem:''' Ilastik is difficult to integrate into CellProfiler.

  * '''Plan:'''
    * Work with Ilastik developers to come up with a way to automate CP's interaction with Ilastik via command line or some sort of client/server protocol.

#### '''Problem:''' Database is not normalized

  * '''Plan:''' 
    * Revisit the [NarrowDB](NarrowDB) idea (and see that page for futher discussion of its benefits
    * '''Decided 2011_11_22''': Drop NarrowDB in favor of HDF5 for per-cell analysis.

#### '''Problem:''' Pipelines don't support aggregation

Some modules aggregate the results from several image sets, producing results
that are used by each image set downstream. For instance, a user might want to
train a worm model and apply it in the same pipeline or might want to create
an illumination correction function and then apply it later in the pipeline.
Users may want to aggregate over different metadata axes - for instance,
illumination correction to time-lapse data where illumination correction might
be done on an entire plate at a single time point (to account for that day's
lamp intensity) and aggregation on all time points for a single site for
tracking (e.g., user request
[http://cellprofiler.org/forum/viewtopic.php?f=14&amp;t=1328#p5413 here]).
Note that there are workarounds (running a few pipelines sequentially) that
have been working fairly well, making this less urgent.

  * '''Plan:'''
    * Handling aggregation (e.g. CorrectIllumination_calculate / apply, TrackObjects) by running the part of the pipeline to the point of aggregation on all image sets being aggregated, then running the remainder using the aggregate result.
      * This sort of pipeline will need to either store or recreate partial results that are computed prior to aggregation and used afterwards - for instance, if an image is filtered prior to aggregation and used afterwards, either all filtered images in the aggregate will have to be saved or the filtering step will have to be performed before and after aggregation.
    * '''Decided 2011_11_22:''' Table until &quot;next&quot; (after UI and multiprocessing)

#### '''Problem:''' Bioformats (and Java) do not play well with WX on Mac

  * '''Possible Plan:'''
    * Move bioformats to its own process, serving metadata and images to requests, similar to the ImageJ-on-Mac implementation
    * : Note - if implemented correctly, could make this switchable from command line.
      * Possible Problem: Bioformats too slow in single-thread mode
        * If bioformats is thread safe, make calls to it nogil and use multiple threads in server.
    * Solved by multiprocessing / bioformats server changes above.

## User interface improvements

#### Make LoadImages/LoadData/Metadata functionalities easier to understand
and use

It's not clear that LoadImages should (almost always) be the first module,
metadata definition/extraction is confusing, the existence of two modules
(LoadImages, LoadData) is perplexing.

  * '''Plan:''' Split/merge the functionality of LoadImages, LoadData, GroupMovieFrames, etc. 
  * Final decision about names of the new modules (with headings in bold): '''Input:''' Images, Metadata, Channels, Groups; '''Analysis''' &lt;insert analysis modules here.; '''Output:''' Images, Data
  * We are assuming a conventional module approach (but see 'To decide' below), with the following modules:

##### &quot;Module&quot; #1: Images

  * '''Function:''' The location of all files to be used in the pipeline is specified based on rules or based on manual selection of folders/subfolders or based on a user-provided text/csv file of image locations or by dragging and dropping. 
  * : MISSING FILE: File:FindFiles - 2011 11 15.png
    * Visual feedback is provided to the user so they can see which image files will be processed. only BioFormats-compatible files are allowed/shown by default
    * Rules can be used to narrow down the list of files (a la iTunes smart playlist UI)
    * The file list is normally refreshed on every run of the pipeline unless the user selects a checkbox NOT to (useful for cases of large directories that have not changed). 
      * A warning may also be given allowing the user to abort refreshing if it's taking a long time (with the refreshing continuing in the background until the user responds).
  * We can now get rid of the file list panel (lower left window in GUI for default input folder)
    * Use ''File &gt; Open Image'' and ''File &gt; Load Pipeline''
    * Or use FindFiles to get visual feedback of what's in a folder
  * Once a selection of rules/methodology to generate the file list is made, clicking on FindFiles shows
    * Visual feedback on the files already selected, rather than settings. By default, the same images will be processed.
    * A &quot;Change files&quot; button (or two buttons: &quot;Change selection rules&quot; and &quot;Refresh using existing selection rules&quot; )
      * Pushing the &quot;Change files&quot; button gives you options to:
        * Refresh the image file list using the same rules as before (or perhaps just changing the parent folder)
        * Change the rules, then refresh image file list
        * Import a file list (and/or rules?) from another pipeline file
  * We are all agreed that we want to get rid of the default input/output folder boxes in the main GUI. 
    * Perhaps add a single question to FindFiles: &quot;Do you want to specify a default input and output folder here, for downstream modules to reference?&quot;
      * Selecting yes allows you to specify the two paths and also tells you that if you want to refer to them in downstream modules that request a pathname, just use (some string TBD) and the default input and output folder will be used each time. 
      * The benefit of doing so is that the same pipeline can be applied to different sets of images by just changing the input/output folder in one module, FindFiles, without fear of accidentally forgetting to change the pathnames in several different modules (ExportToSpreadsheet, SaveImages, etc).

##### &quot;Module&quot; #2: Metadata

  * '''Function:''' Handles metadata that is externally stored. Enables either metadata extraction from image filenames/paths or loading a text/csv file of information that the user can match to the images from FindFiles
  * : MISSING FILE: File:AssociateMetadata - 2011 11 15.png
    * Alternate names: AssociateInfoWithFiles, Link/MatchInfo, AddImageInfo, AddFileInfo
    * Visual feedback is provided to the user: Image file list from FindFiles + extracted/collected metadata per image
    * User can either load a csv of metadata (e.g., plate layout + treatments) in which case they typically need to connect it to the original images. Or they can include the metadata in the loaded filelist used by FindFiles, in which case, AssociateMetadata needs to recognize this information automatically.

##### &quot;Module&quot; #3: CreateImageSet

  * '''Function:''' The identity of different frames within and between files is associated (e.g., channels of the same field of view are defined, time or 3D relationships are defined, and groups/batches of images are defined, such as plates. 
  * : MISSING FILE: File:CreateImageSet - 2011 11 15.png
    * Alternate names: DefineImageRelationships
    * Visual feedback is provided to the user of the final image set list, plus any image groupings that are defined.
    * Metadata from the image header may be extracted and used to help with image set creation or prompt for user confirmation (a la Bio-Formats) 
    * Note that this mockup does not include settings for handling the more complex cases: stacks, movies, etc. Perhaps an &quot;Advanced&quot; button that reveals more?

##### Simplest use case: Single folder of single-channel images

  * '''FindFiles:''' Select folder selection, check 'yes' to processing all image files in that location 
  * '''AssociateMetadata:''' Check 'no' to extract metadata from file/paths, and 'no' to info in csv. 
  * '''CreateImageSet:''' Check 'no' to defining relationships between channels, and name the single channel 

#### To decide

  * Actual names of these modules TBD.
  * Actual format of these modules TBD. These functionalities could reside as:
    1. Conventional modules
    2. Conventional modules that are pre-loaded into the pipeline window upon CP startup (but this encourages people to write a pipeline from scratch vs downloading an example pipeline
    3. Conventional modules that are permanently 'stuck' at the top of (or above) the pipeline window
    4. Tabs in a wizard that is separate from the pipeline window and must be completed prior to running the pipeline
    5. Pull the FindFiles functionality OUT of the pipeline. The pipeline will only contain Associate and image processing modules.
  * Be sure that our solution handles images that are color... do we need to incorporate the functionality of ColorToGray module in all this as well?
    * Ray says: We should handle RGB splitting in one of three ways:
      1. later in the pipeline
      2. as an option in FindFiles.
      3. automatically in FindFiles, the same way we handle T/C/Z.
    * : I actually prefer the last. It's not like CP can really do anything much with RGB images. We could make it a preference, with default being to split. 
  * Refresh behavior - as written above, refresh does NOT happen by default upon each pipeline run, but that's possibly the wrong answer; also, the current mockup (see figure) shows live refreshing, which is probably also not ideal.
    * Ray: For speed's sake, the first time the director(ies) are searched, we cache every file found (we have to list all of them, anyway) regardless of any filters, along with the rules in findfiles used to filter those files for display, and any in-file metadata extracted by bioformats. The user only sees the filtered files, but debugging FindFiles from the cached result is still possible.
  * Image groups: Subsets of images which are processed independently; used for batches, movies and aggregation operations such as illumination correction and projections
    * Should groups be created at the outset (e.g., CreateImageSet) or in the module which requests them?
    * Should multiple (possibly overlapping) groupings be allowed?
  * Whether to keep the concept of an output file
  * Additional comments, mainly from Ray: [media:Temp_LoadImagesRoadmapIdeas.rtf](media:Temp_LoadImagesRoadmapIdeas.rtf)
  * What files should be produced when running a CP pipeline?
    * Alternative #1: 
      * Pipeline file (.cp) - text with modules and settings plus the image set file list (and metadata) as processed
      * Output file - which includes all the information in the above plus measurements
    * Alternative #2:
      * Pipeline file (.cp) - text
      * Image set file (.cpi) - text (csv, right?). A text file is created upon running the pipeline (or upon hitting a button within the module) that can be stored/shared/viewed outside of CP and can be loaded by FindFiles in the future if desired. 
        * Mark: FindFiles would need to distinguish between 2 possibilities: (1) a flat list of files (e.g., output of FindFiles), or (2) an image set list of files (e.g., output of CreateImageSet). 
        * Anne: I assume that even for crazy-huge experiments (&gt; 1 million images), the pipeline file would not end up unmanageably large, right?
          * Mark: File paths + metadata for Crispino project (330k images) was 100MB
      * Output file - which includes all the information in the above plus measurements

##### Alternative option

  * Users create an album of files they want to process, through a totally separate step/wizard
  * The pipeline file is solely the image processing modules (and export modules? but the locations where they are saved might depend on the album)
  * When a user loads a pipeline and wants to run it, it's up to them to choose a prior-defined Album on which to apply the pipeline.

##### Take similar approach for export modules

  * '''Plan:''' In parallel manner to the refashioning of the Load modules, the Export modules (to spreadsheet, database, etc) should be combined into one and placed at the end of the pipeline, replacing the default output folder in the process. SaveImages probably needs similar attention.

### Add module test modes and simplified views

  * '''Problem:''' Choosing settings for modules in CellProfiler can be overwhelming for new users (ref. user requests [http://cellprofiler.org/forum/viewtopic.php?f=16&amp;t=1329#p5940 here], [http://cellprofiler.org/forum/viewtopic.php?f=14&amp;t=1328#p5288 here] and [http://cellprofiler.org/forum/viewtopic.php?f=14&amp;t=1328#p5377 here]).
  * '''Plan:''' 
    * Allow modules to have certain settings marked as advanced, so that users can toggle between a simple and advanced view of the settings within a module. Settings will be marked as advanced (or not) by default for a particular module but a user can also change the 'advanced' status of a setting within a module in a pipeline and that status will be saved with the pipeline. This enables creating simple pipelines with only a few visible settings (with the remaining advanced settings still readily available).
    * Create interactive test modes specific to particular modules
    * Rely on [http://www.comp.leeds.ac.uk/scsajp/applications/paramorama/index.html Paramorama] for an intense test mode that works for all modules. 
    * Perhaps adapt Paramorama to accept ground truth and tell user which settings most closely match the ground truth.

### Create a visual programming view

  * '''Problem:''' The current pipeline view renders module inputs and outputs somewhat obscure for new users. Biologists love visual programming software like Pipeline Pilot and KNIME; this format eases understanding of what inputs and outputs are required.
  * '''Plan:''' 
    * Create a new visual programming view, where modules are nodes that can be connected based on inputs and outputs. 
    * Allow toggling between traditional pipeline view and new visual programming view.

### Enable an alternative display model

  * Don't use matplotlib to display images, it's too slow and eats too much memory

#### Option 1

  * User picks images and objects to watch as pipeline progresses
  * Rather than opening multiple display windows, just one is opened with the ability to navigate to different steps and outputs of the pipeline.
  * UI lets user composite images and objects (e.g. DNA channel is blue, Actin is red, display nucleus and cell object outlines)

#### Option 2

  * The panel currently known as the settings panel has two tabs: left = Settings; right = Results
  * The results tab shows, for the selected module, what is currently the contents of the module display window. 
  * Users can switch between the two tabs or can pop one out (most likely, the results tab), which would give the functionality described in Option 1 above.
  * Individual modules' results windows should be undockable as well, so users can view the results of two different modules side by side.

### Provide user with regexp builder for pattern matching of filenames/paths

'''Problem:''' Regular expressions are often important but hard to understand
for novice users (ref. forum posts
[http://cellprofiler.org/forum/viewtopic.php?f=14&amp;t=1328#p5288 here],
[http://cellprofiler.org/forum/viewtopic.php?f=14&amp;t=1328#p5325 here],
[http://cellprofiler.org/forum/viewtopic.php?f=14&amp;t=1328#p5377 here] and
[http://cellprofiler.org/forum/viewtopic.php?f=16&amp;t=1329#p5940
here]).&lt;br&gt; '''Plan:''' Suggestions:

  * Vebjorn: Use a builder: [http://txt2re.com/](http://txt2re.com/)
  * Lee: Line up a bunch of example files and try to find the smallest edit distance between each. Use that information to discern a pattern of variability between the files to find the fields that need to be extracted.
  * Ray: Keep a list of perviously used regexps (in the user preferences), and present them to the user ordered by some heuristic like # of of metadata fields extracted * fraction of images matched.
  * Lean on BioFormats to knows the naming conventions/channel IDs for some microscopes and will extract metadata using those conventions

### Allow users to add notes to pipeline window

'''Problem:''' Users are sometimes disoriented when skimming through their
list of modules in a pipeline. &lt;br&gt; '''Plan:''' Allow them to add
headers above sets of module, like this: -- Setup LoadImages IllumCorrectApply
-- Find &amp; measure Nuclei IdentifyPrimary MeasureObjectAreaShape
Alternately, allow insertion of some sort of visual divider (ref. user
suggestion [http://cellprofiler.org/forum/viewtopic.php?f=16&amp;t=1329#p5940
here])

### Allow users to enable/disable modules

'''Problem:''' Users may want to avoid certain module operations temporarily,
but would want to do so later (e.g., saving images, object tracking. Ref. user
request [http://cellprofiler.org/forum/viewtopic.php?f=14&amp;t=1328#p6130
here]). &lt;br&gt;

  * The dependency graph should help with resolving issue here?

### Create more informative image/object display

'''Problem:''' Users have trouble finding which module generated a particular
output image or object.&lt;br&gt; '''Plan:'''

  * Discreetly highlight the module when the user mouses over the image/object subscriber
    * Ray says: This is going to be difficult or impossible on the Mac, at least via WX, and not that nice on Windows, even (it will have to be via the idle event, I think).
  * Display the originating module in the drop-down image/object subscriber list or as a display next to the drop-down

### Disable re-use of image/object names in pipeline

'''Problem:''' Users sometimes re-use names ostensibly to save memory. This is
not a big deal, except in test mode, when things break down.&lt;br&gt;
'''Plan:''' Do one of the following

  1. (a) Warning to reuse names, (b) deprecate reusing names (possibly indefinitely), (c) fix the test mode bug above
  2. (a) Error to reuse names (b) make pipeline.load() fix up old pipelines that reuse names
    * Anne votes for #2 as long as the root cause of memory issues is dealt with
      * Ray: Should be able to clear images when their last subscriber is done (except in test mode). 
      * Mark: Dispense with ConserveMemory

### Pretty document view of pipeline

  * '''Problem:''' It would be nice to automatically generate a document that can be used to produce publication-ready figures or hand to a collaborator as a ready-made pipeline tutorial.
  * '''Plan:''' Generate a nicely typeset document that describes the pipeline (one section per module), including the images from one cycle as examples.
    * Table containing all the settings in small text.
    * Exclude modules where the eye is turned off.
    * Ideally an editable document. Maybe even a Word document, if we can't think of a better format.
    * Suitable for including in the supplement of a publication, or for showing to collaborators in order to explain what is going on.
    * Also save all the images from one cycle as individual files.

### Image previewer

  * '''Problem:''' It's time-consuming to preview images before starting image assay development. It's possible to do this in CPA but that's an extra step we'd rather not do.
  * '''Plan:''' Make use of thumbnails (if they exist) and show them in FindFiles and/or CreateImageSet
  * Also see [http://dev.broadinstitute.org/imaging/privatewiki/index.php/2008_05_16_Image_Viewing_Tools%2C_Nieland-RNAi_platform-Thomas_Nieland_%28Broad_Platform%29 here] for an example project (private wiki)

## New features

  * Improve TrackObjects
    * 3-d segmentation within the scope of TrackObjects
    * Amber Jolly's code for TrackObjects
      * IAD checkin (Oct): Doesn't seem too different from LAP ([http://dev.broadinstitute.org/imaging/privatewiki/index.php/David/Anne_update#2011.10.27_(Th) wiki]); not much enthusiasm for incorporating 
    * Representation/visualization of results of TrackObjects (Rupinder Singh's work)
    * Mechanism for manually editing results of TrackObjects 
  * Support ijv labeling in all modules (overlapping worms)
  * Improve machine-learning segmentation algorithms and interfaces
    * Lee's eigentexture improvements. Also look into NNMF, dictionary learning.
    * example from scikit [http://venefrombucharest.wordpress.com/2011/09/19/dictionary-learning-in-scikit-learn-0-9/]
  * Create new algorithms for worms (especially on agar)
  * If we switch to git, we need to figure out how to use git-hash based version checking. Or just start hardcoding in versions.
    * For batch profiler, read the GIT hash or SVN:ID from the pipeline and either find or build the appropriate CellProfiler from github:CellProfiler.
      * Also store 12-digit timestamp.
    * For compiled versions, display a &quot;nice&quot; version number, starting at &quot;2.0.0&quot;
    * Compare pipelines and CP versions with 12-digit timestamp, but try to display more friendly information.
  * out-of-order and on-demand-processing - modules should be explicit about order of processing (e.g., TrackObjects needs image N to finish before N+1). 
    * This is necessary for multiprocessing and distributed processing to function correctly.
  * Various issues in this [https://docs.google.com/document/d/1ed7kdI8L1RWWp8yrYSD0lOmK-NBiVUOB_9AUQT3SWI0/edit?hl=en_US# document] might be considered. The bottom became something of a dumping ground for future changes.

## Ongoing work

  * Fix bugs and implement feature requests that are interesting, broadly useful, or at least not time-consuming (Lee)
  * Release versions of CellProfiler as needed'' (next release to include worm toolbox improvements)'' (Lee)
  * Track ImageJ 2.0 development so CP does not get out of synch (Lee)

