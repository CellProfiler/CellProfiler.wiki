== Overview ==
The CellProfiler developer community plots out its ideas and plans for future development here. 

The roadmap is not intended to replace our detailed bug-tracking/feature request system, which is available via Github "Issues".  Instead, our goal for the roadmap is to stay big-picture and prioritize plans.

''For Imaging Platform members, see also the [http://dev.broadinstitute.org/imaging/privatewiki/index.php/2008_09_01_CellProfiler_Software_grant_%28Imaging_Platform%29#Workplan workplan] specific to aims of the CellProfiler software grant.
''

==Project improvements==
==== '''Problem:''' CellProfiler's developer community lacks good mechanisms for input and contributions ====

* '''Plans ''(mostly settled)'':'''
** Encourage people to write and distribute modules, by hosting hackathons and creating a public repository for contributed modules and pipelines (TODO: Peggy Anthony)
*** We will use Drupal, linked from cp.org
*** As modules become popular, vet them, and include them in the main distribution of CellProfiler
*** As pipelines become popular, include them as example pipelines on cellprofiler.org
** Host in-person developer's conferences periodically to help guide outside developers and incorporate their feedback into the local team's plans. 
*** First session (for planning): CellProfiler planning session Monday, November 21, 2011 at the Broad Institute in Cambridge, MA, USA (the cellprofiler-dev email list has been invited)
*** Future session (hackathon): Invite cp-dev and cpa-dev mailing lists, hopefully bring in Ray, and people from ETH, EMBL, UToronto, etc
*** Locations: often at the Broad Institute (Cambridge, MA, USA), but definitely hold some in Europe
*** Frequency: perhaps every 6 months at first
** Update content of Developer's wiki (TODO: Mark still working on bringing the style guide up to date)
** Move Developer's wiki to github's wiki.  This makes it possible to unify contributor management and wiki access, vs. managing two separate logins.  It would also give us the ability to edit wiki pages offline and resolve conflicts, via a git repository. (TODO: Anne will fix some remaining broken formatting)
** Open bug-tracking to outsiders by importing current Jira system to github's issue tracker. This solves [https://jira.broadinstitute.org/browse/IMG-9 IMG-9].  TODO: Ray will write scripts to import current JIRAs into github ([http://develop.github.com/p/issues.html Issues API]).
* '''Proposed plans for enabling external developers to contribute to the CellProfiler project'''
** Underlying philosophy: The CellProfiler project is currently largely developed at the Imaging Platform, missing out on the opportunity to leverage helpful work from a larger community of developers, and to meet the needs of a larger user community represented by this diversity.  Still, we want CellProfiler to be high quality and our experience so far is that people implement features for CellProfiler without investing the effort to check that they work properly and to write sufficient tests for them. We want to support the developer community without it draining too much time nor creating a maintenance nightmare.
** The official version of CellProfiler will be managed by the Imaging Platform team. This ensures that the official version of CellProfiler for release is maintained at very high quality, keeping maintenance to a manageable level, which is an important constraint for the project. Changes to this main version are accepted as follows:
** Relatively small changes (bug fixes, patches, changes to a particular module, etc):
*** Lee, other Imaging Platform members and a few other people in the outside CP community have direct access to commit changes to this version. All are required to submit unit tests for their code.
*** Those without permissions to commit directly, or wanting to submit code without unit tests can submit patches by email to cp-dev, for Lee to assess, create unit tests, and commit 
** Relatively extensive changes (e.g., that require changes in multiple places in the code)
*** Developers can create a branch to implement and test their changes. When stable, the developer can request that Lee assess it prior to merging back into the main version.  
*** To prevent branches from becoming permanently forked from the project:
**** The developer should keep their branch current by pulling changes from the main project
**** Prior to embarking on a branch, the developer should coordinate in advance the direction they are planning as well as technical details of their plan, to ensure that the plans are not inherently incompatible with the planned directions for CellProfiler (through CellProfiler hackathons, informal visits with Lee, or via the cellprofiler-dev mailing list)
**** Each branch should have as small, constrained a goal as possible (as opposed to a branch that contains multiple massive changes).  This will ease the ability and likelihood that the branches will eventually be successfully merged back into the project.
* Vebjorn's comments:
** This is what I initially understood alternative #1 to be. Is it accurate to say that the difference between alternatives #1 and #3 is the size of the group that can commit to the core branch? (In #1, it's a large group consisting of most people who contribute to CP with some regularity, in #3 it's Lee and his most trusted lieutenants.) If so, then:
*** Alternative #3 is essentially the github model: easy for people outside the core group to branch and add their improvements in the own branch, keep the branch alive, and ask for it to be merged. And #1 is the CVS/SVN model, where merging from other repositories and branches is so painful that it's easier to let a bunch of people commit to the trunk and fix any problems later. I suppose #2 is the world before version control, where people email patches to the maintainer?
*** I like #3.
* Ray's comments:
** If we replace "email to cp-dev"  with "open a pull request on github" (or send a patch to cp-dev in git format, if they prefer), this is the github model.  Lee + lieutenants have write access to the github repo.
** Question: does this still use the three-branch model (release/stable/dev), or are we trying to stick to a single branch of development with less sweeping changes?
*** (Lee) In general, I like having release branches for releases and patches to releases and a main branch which is stable. With the GIT model, extensive development could happen in a cloned repository or on a branch - I wouldn't want in any way to imply that the branch was usable and I think that stable/dev implies that the dev branch is somewhat useable. I'm in favor of having one main stable development branch (hope that is not a contradiction), one branch per release, and development that is not stable done in a cloned repository or a branch whose name makes it clear that it is completely unsupported.
**** Ray says: This sounds a lot like GitHub's (the company's) workflow: [http://scottchacon.com/2011/08/31/github-flow.html].  I'm good with that.
* Lee's comments
** I want to set people's expectations
*** New modules should NOT be added to CellProfiler/cellprofiler/modules/plugins: they should be submitted to the Drupal repository (with minimal review).
*** New modules added to CellProfiler/cellprofiler/modules would be accepted after review and would have to be accompanied by unit tests, but acceptance of new modules is exceedingly rare since most often new functionality is added as options in existing modules.
**** I think the process would be to Jira a pull request and then I would handle the Jira as I would others
***** Ray asks: When you say "Jira" do you mean the actual Jira at the Broad?  Or can we use the pull requests at github to handle enhancements and proposed bugfixes, and bug reports for handling enhancement requests and bug reports?  Jira is a less-good choice for many reasons.  Same question for the next bullet.
***** Lee answers: sorry - we should replace Jira with that's open to viewing at the least. It's a balancing act:
****** users who file accurate bug reports to clear problems should be able to do that easily (see just about any Jira filed by Mark)
****** we don't want the bug tracking system to be used to answer questions that should be addressed in the forum. Example of what I don't want: [http://drupal.org/node/1326056] [http://drupal.org/node/1232146] [http://drupal.org/node/1325890] [http://drupal.org/node/569244]
******* Ray says: I think the multiple chain of: (using cellprofiler, knowing the website, finding the source at github, creating an account, opening an issue) should filter out most of these.  I think you might have to trust your lieutenants to filter out this sort of thing.
******** Ray also says: almost all bugs seem to come in through the forum.
******* Rays says: Speaking of lieutenants, I think we need an  '''open''' and simple bug tracker, so you can actually have trusted lieutenants do some of the work of dealing with bugs and pull requests (classifying, filtering, closing).  Jira is not simple, nor particularly open (even when exposed to the world, unlike the Broad's tracker, it's too baroque to be truly open, I think).
******* Ray finally adds: I think we should be open to multiple flows of bugs and patches:
******** bug report leads to pull request leads to an enhancement request targeted to the particular pull request / branch to add tests, fix up code, etc.
******** pull requests lead to new named branches with additional bug reports for fixing up parts of that branch lead to future pull requests.
******** I think separating the two ideas (bug report = problem or request for enhancement, pull request = code to address problem or enhance code) can be useful.
*** Bug fixes would be Jira'ed and a pull request would be accepted rapidly for clear bugs and less rapidly if it wasn't clear that there was a bug. Any bug fix accompanied by a regression test would be accepted almost instantaneously for a clear bug
*** New features
**** Hannes's sampling code is an example of a new feature which I quickly integrated. He was careful to make a minimum of assumptions about the code base and made sure his code touched the code base at very few points. I would be more likely to pull that sort of request.
**** Any feature that changes analysis results for existing pipelines has to be compelling to be considered for inclusion
**** Changes to existing modules
***** Changes that make outstanding improvements, but don't have documentation, provide for backwards compatibility for pipeline files or have unit tests will have to be Jira'ed so that I can do the necessary work
***** Changes that make outstanding improvements and do have tests and backwards compatibility would be accepted after minimal review
***** Changes that add new functionality of questionable value need to be reviewed by the group - developers should consider whether a plugin module could be submitted
**** Changes to CellProfiler internals
***** The architecture should be discussed by the group
***** The developer should consider alternative ways to solve the problem. For instance, if someone wants to integrate a connection to a LIMS, s/he should consider ways to run CellProfiler as a process instead.
***** Changes should not cause regressions in CellProfiler operation
***** We should let people add a new morphology function, filter or imaging technique to the code base with a quick review or almost no review if test code is included. We should encourage people to add new functions to modules like "Morph" or to integrate more extensive techniques into plugin modules
*** Nice people
**** Writing unit tests, making high quality build scripts or contributing thoughtful, high-quality changes should get you commit privileges quickly
**** People who write plugin modules deserve attention and encouragement. They should get checkin privileges and write access to the Wiki to document their work.
** '''To decide''': decide between SVN and Github (and/or hybrid/mirror approaches)
*** Ray says: I would argue for git/github.  It's a much better approach: git and github are very oriented towards attracting new developers and making it easy to contribute, creating branches for new features and pulling those changes back in is much easier, git is much faster and allows one to work offline (with full history, commits, switching between branches).  It also gives us a lot more flexibility for adding external lieutenants to the project.
**** For similar reasons, I would argue for using the github issue tracker.  It's not perfect, but I don't think it's worse than Jira.
**** We shouldn't try to mirror to SVN, as it's a pain and loses history from merges.
**** We should use release branches and "master" for stable development in the github/CellProfiler/CellProfiler repository.  github provides SVN access [https://github.com/blog/626-announcing-svn-support],[https://github.com/blog/644-subversion-write-support] though it's still a bit limited and perhaps possibly confusing to the git history.
***** I also like the idea of using CruiseControl or Jenkins to run the unit tests on every named branch in the repository, as github (the company) does in their workflow.

==Infrastructure improvements==
===='''Problem:''' CellProfiler cannot handle very large analysis runs, except for on a cluster.  The memory usage for the measurements structure is too high.====
(Secondarily, MAT-format is a poor choice, because there is poor support outside of Matlab.)
* '''Plan:'''
** Change the data output format to an on-disk store
*** We decided to continue to support output files (both HDF5 and MAT) since the overhead is low.
*** '''To decide:''' HDF5 vs. sqlite vs. <strike>Matlab</strike> vs. ImageRail/SDCubes vs. ?
**** Mark: SciLab/Octave? (ref. user suggestion [http://cellprofiler.org/forum/viewtopic.php?f=14&t=1328#p5528 here])
*** '''Decided: 2011_11_22:'''
**** Stay with current HDF5 based format, with index+data arrays.
**** If ISAC standard comes up with something better, we can move to that.  Lee will stay involved in the ISAC process.
**** If future HDF5 (HDF6?) has some sort of sparse/masked array type, we could move to a 2D data format indexed by imagenumber/objectnumber.
**** We will leave in .MAT as an output format.
*** This Problem/Plan is intricately linked to the UI improvements under consideration, so they have to be considered together.
*** This is a high priority for Lee.

==== '''Problem:''' CellProfiler is slower in non-cluster mode than it should be.====
Multicore machines support much greater computational throughput than we take advantage of with the current single-computational-thread CP.
Many of our users have access to powerful desktop machines, but not to a cluster.
In addition, these users probably have access to a number of powerful desktop computers, within their lab.
Note that this is not a high priority for the Broad environment.
Note also that separating the GUI from the processing would more readily enable power users to use CP modules as a library (see cellprofiler-dev email from Roy Wollman 10-27)
* '''Options:'''
** Speed improvements - multiple approaches: multithreaded, multiprocessing, cluster, distributed processing
*** Costs/benefits of:
**** Multithreading (see below, the section on responsiveness)
***** Multithreading is logically breaking and executing a single job on the same processor simultaneously with the results being combined at the end of processing; the processor multitasks by switching between threads.
***** Cost: complexity
***** Benefit: easier to debug than multiprocessing
***** Cost: GIL makes it difficult to get full benefit of multiple cores.
**** Multiprocessing
***** Multiprocessing is running several jobs at the same time, one per processor
***** Benefit: close to N times faster on N cores (assuming fast reading of images)
***** Cost: complexity
****** Need to have a mechanism to manage failure in managed processes.
***** Cost: probably want to use something like 0MQ for communication, so we have a new dependency.
***** Cost: difficult to debug subprocesses, unless we do some special hacking to manage stdin/stdout/stderr. Lee: If we structure this right, all code could be executed in-proc with a switch. Alternatively, you could start the debugger on the server process and debug there. There are some benefits here - imagine being able to package a "bad" example and consistently replay it into the server.
***** Benefit: easy to separate bioformats into its own process.
***** Benefit: 64-bit processing on Mac, while still using 32-bit wxpython for GUI.
**** Cluster processing
***** Cluster processing is (generally) carefully managed and scheduled jobs running on a large, homogenous set of computers. (contrast Distributed processing)
**** Distributed processing
***** Distributed processing is taking advantage of a heterogenous set of computers as they become available, often via using idle desktop machines. (contrast Cluster processing)
***** Unify website's distributed computing model with desktop model
***** Address issues of fault-tolerance
*****: Ray's thought: circular job queue, jobs removed when results are returned.  Requires careful error catching and reporting to make sure failing jobs don't circulate indefinitely.
* 'Proposed solution' The following is the solution proposed at the 2001_11_20 meeting.

[[Multiprocessing_board.JPG]]

** Use cases
*** 32-bit Mac GUI, 64-bit executable, can't run Java AWT in same process as WX
*** Interactive pipeline execution
**** Modules can have an interactive user-interface component
*** Pipeline with grouping and aggregation
**** Modules need the input of all images in a group to produce a single aggregate output
**** Modules need all measurements in a group before performing a final analysis
*** 8-core desktop machine processing a pipeline at microscope acquisition speed
*** Informal distributed processing using spare cycles of desktop computers
*** Cluster image processing
*** Worker machines do not use the same file namespace as the UI process for multiprocessing
*** ImageJ plugin execution
** Requirements inferred from use cases
*** UI must be in a separate process from pipeline execution
**** 32-bit Mac GUI, 64-bit executable
**** multiprocessing
*** Images must be servable from the UI machine
**** UI machine is in different file namespace / filesystem is inaccessible
*** ImageJ in separate process
**** can't run Java AWT in same process as WX
** Plan
*** UI process
**** in charge of displaying and editing pipeline
**** in charge of dispatching  image sets for execution
*** Worker process
**** responsible for executing pipeline
*** Bioformats webserver
**** image request - decode URL, fetch file, return image format binary blob (e.g. 16-bit .png)
**** metadata request - turn metadata into XML and transmit
**** image save request - write file as directed by URL
*** ImageJ server
*** Pipeline execution wire protocol
**** UI packages pipeline + URL measurements in an HDF5-encoded binary,
**** UI send the binary to the worker process with instructions:
***** Am I in test mode? (if so, UI communicates with a single worker which holds onto pipeline state)
***** What modules to execute if I am in test mode.
***** What modules will have display windows.
**** Worker runs the pipeline, possibly holding onto its state if in test mode
***** For modules with display windows, pickle the contents of display_data
****** Only things allowed are numpy arrays and simple objects like primitive types, dictionaries, lists and tuples
****** Pickled contents get sent to UI with some message identifier that tells the UI which module displays the data
****** the module "display" method is run using the pickled data
****** requires rewriting many modules' display() methods
***** Interactive modules can pickle some data into a blob from within the worker process. The worker process sends the blob to the UI which runs the module's "run_interactive" method which returns data that can be used by the worker process (which continues when it gets the message back)

==== '''Problem:'''  UI unresponsive during processing====
* '''Plan:'''  Improve CellProfiler pipeline threading model
** GUI thread / pipeline thread / message passing using GUI events

==== '''Problem:''' The build process for CellProfiler is problematic in some ways and for some platforms. ====
This issue is quite separable from the rest of the items on our list, so easy to divide up the work.
* '''Plan:'''
** Mac 64-bit build
** Linux build (Student at WNEU is working on this)
** Run Cruise Control as a service in the Mac and PC platforms so that it starts if computers are rebooted
** Detect regressions in execution times for pipelines
*** RPM
*** Cruise control on Linux
** '''Decided 2011_11_22''':
*** Investigate  Hudson/Jenkins for testing, which might have better git integration.
*** Investigate making CellProfiler more of a python+prereqs shell (infrequently updated) with an updatable set of python scripts (easily updatable).


==== '''Problem:''' Ilastik is difficult to integrate into CellProfiler. ====
* '''Plan:'''
** Work with Ilastik developers to come up with a way to automate CP's interaction with Ilastik via command line or some sort of client/server protocol.

==== '''Problem:''' Database is not normalized====
* '''Plan:''' 
** Revisit the [[NarrowDB]] idea (and see that page for futher discussion of its benefits
** '''Decided 2011_11_22''': Drop NarrowDB in favor of HDF5 for per-cell analysis.

==== '''Problem:''' Pipelines don't support aggregation====
Some modules aggregate the results from several image sets, producing results that are used by each image set downstream. For instance, a user might want to train a worm model and apply it in the same pipeline or might want to create an illumination correction function and then apply it later in the pipeline. Users may want to aggregate over different metadata axes - for instance, illumination correction to time-lapse data where illumination correction might be done on an entire plate at a single time point (to account for that day's lamp intensity) and aggregation on all time points for a single site for tracking (e.g., user request [http://cellprofiler.org/forum/viewtopic.php?f=14&t=1328#p5413 here]).  Note that there are workarounds (running a few pipelines sequentially) that have been working fairly well, making this less urgent.
* '''Plan:'''
** Handling aggregation (e.g. CorrectIllumination_calculate / apply, TrackObjects) by running the part of the pipeline to the point of aggregation on all image sets being aggregated, then running the remainder using the aggregate result.
*** This sort of pipeline will need to either store or recreate partial results that are computed prior to aggregation and used afterwards - for instance, if an image is filtered prior to aggregation and used afterwards, either all filtered images in the aggregate will have to be saved or the filtering step will have to be performed before and after aggregation.
** '''Decided 2011_11_22:''' Table until "next" (after UI and multiprocessing)

==== '''Problem:''' Bioformats (and Java) do not play well with WX on Mac====
* '''Possible Plan:'''
** Move bioformats to its own process, serving metadata and images to requests, similar to the ImageJ-on-Mac implementation
**: Note - if implemented correctly, could make this switchable from command line.
*** Possible Problem: Bioformats too slow in single-thread mode
**** If bioformats is thread safe, make calls to it nogil and use multiple threads in server.
** Solved by multiprocessing / bioformats server changes above.

==User interface improvements==

=== '''Problem:''' LoadImages/LoadData/Metadata functionalities are difficult to understand and use ===
It's not clear that LoadImages should (almost always) be the first module, metadata definition/extraction is confusing, the existence of two modules (LoadImages, LoadData) is perplexing.
*'''Plan:''' Split/merge the functionality of LoadImages, LoadData, GroupMovieFrames, etc. 
* Final decision about names of the new modules (with headings in bold): 
**'''Input:''' Images, Metadata, NamesAndTypes, Groups
** '''Analysis''' &lt;insert analysis modules here.
** '''Output:''' Images, Data
* We are assuming a conventional module approach (but see 'To decide' below), with the following modules:
==== "Module" #1: Images ====
* '''Function:''' The location of all files to be used in the pipeline is specified based on rules or based on manual selection of folders/subfolders or based on a user-provided text/csv file of image locations or by dragging and dropping. 
*: [[Images_module_mockup.png|500px|thumb|center|Images mockup]]
** Visual feedback is provided to the user so they can see which files will be processed.
*** Re: movies, stacks - Just the files will be shown, rather than component slices.
*** Hover over filename: Shows tooltip/thumbnail
** Rules can be used to narrow down the list of files (a la iTunes smart playlist UI)
** The file list is normally refreshed in a separate thread on every run of the pipeline or if files change, unless the user clicks "Pause refresh" (useful for cases of large directories that have not changed). 
*** A warning may also be given allowing the user to abort refreshing if it's taking a long time (with the refreshing continuing in the background until the user responds).
** Loading other input file types: Illumination correction, ilastik classifier, FilterObjects rules.
*** All files found will be shown, not just BioFormats-compatible, because user can filter out unwanted ones
*** Choose these files here, and have Metadata/NamesAndTypes sort them out/link to images, e.g., associate 1 rules file per plate.
* We can now get rid of the file list panel (lower left window in GUI for default input folder)
** Use ''File > Open Image'' and ''File > Load Pipeline''
** Or use Images to get visual feedback of what's in a folder
** Two types of files can be imported via this module:
**# A linear list of files (e.g., output of Images)
**# An image set list of files (e.g., output of NamesAndTypes and/or Grouping; see below).
*** Both of these file types can be decorated with columns so that Images can distinguish between them.
** Someday, we may let it connect straight to an instruments's DB and grab all files and metadata.
* We are all agreed that we want to get rid of the default input/output folder boxes in the main GUI. However, we would like to keep the default folder concept, e.g., the same pipeline can be applied to different sets of images by just changing the input folders in the Image module without fear of accidentally forgetting to change the pathnames in several different modules
** There seems to be no need for a default input folder, since it will be replaced by the Image module functionality.
** The default output folder is asked for only by the Export modules, which will have their own separate section. Therefore, the output location should be obtained at that point, and referred to by a appropriate placeholder (name TBD) if needed by the upstream analysis modules (input folder caching and rebasing will need to be dealt with)
* The output of the expensive file-system searching and file-based metadata extraction is the only output of these initial modules that should be cached.
** For speed's sake, the first time the director(ies) are searched, we cache every file found (we have to list all of them, anyway) regardless of any filters, along with the rules in Images used to filter those files for display, and any in-file metadata extracted by bioformats. 
** The user only sees the filtered files, but debugging Images from the cached result is still possible.

==== "Module" #2: Metadata====
* '''Function:''' Handles metadata that is externally stored. Enables either metadata extraction from image filenames/paths or loading a text/csv file of information that the user can match to the images from Images
*: [[Metadata_module_mockup.png|500px|thumb|center|AssociateMetadata mockup]]
* This module can use add regexps or an automatic extraction method TBA to pull more data out of paths/filenames
* Visual feedback is provided to the user: Image file list from Images and extracted/collected metadata per image
** Re: movies/stacks - Individual slices from each files will be shown.
* User can either load a csv of metadata (e.g., plate layout + treatments) in which case they typically need to connect it to the original images. Or they can include the metadata in the loaded filelist used by Images, in which case, Metadata needs to recognize this information automatically.
* The output of this module should not need to be cached, but all of its rules should be. It should be fast enough that there's no need to store its output.  Its input is whatever was extracted by Images, which is cached.

==== "Module" #3: NamesAndTypes ====
* '''Function:''' The identity of different frames within and between files is associated (e.g., channels of the same field of view are defined)
*: [[NamesAndTypes_module_mockup.png|500px|thumb|center|NamesAndTypes mockup]]
** Visual feedback is provided to the user of the final image set list, plus any image groupings that are defined.
** Metadata from the image header may be extracted and used to help with image set creation or prompt for user confirmation (a la Bio-Formats) 
** For handling the more complex cases (stacks, movies, etc): Define groups in next module
* Color handling: Include the same functionality of the ColorToGray module
** By this point, RGB images have been identified as such. These images are automatically split apart, with the appropriate number of channel naming UIs (e.g., "[Metadata_Red] is named [OrigRed] and loaded as an [Image - grayscale])
** Modules which require handle color (e.g., UnmixColors) are prompted for the identity of the individual channels.
* This module should be able to recompute its output quickly enough that it's not an issue to recompute each time.  (If not, we can cache it, but not give the user control of regeneration.  It regenerates whenever it's necessary, i.e., its input changes). 
** This means we have to limit the ability of the user to modify the imagesets at this point, but having a "skip" (alternatively, an opt-in "include") checkbox for each imageset (possibly in tree form, to allow subdirectories to be toggled as desired?) is sufficient.  These choices should be stored as well.
* The final image set list output will be stored in the .cpi file (see below).

==== "Module" #4: Groups ====
* '''Function:''' Groups/batches of images are defined (e.g., such as plates) as well as time or 3D relationships are defined.
*: [[Groups_module_mockup.png|500px|thumb|center|Groups mockup]]
* Image groups: Subsets of images which are processed independently; used for batches, movies and aggregation operations such as illumination correction and projections
** We decided to create groups at the outset rather than in the module which requests them?
** Should multiple (possibly overlapping) groupings be allowed? 
*** Not yet. We will allow only 1 group for now, but we foresee use cases, e.g., grouping per-plate for illumination correction and then per-row for normalizatio, grouping per-plate for illumination correction and then per-row for normalization.

==== Example use cases ====
'''Single folder of single-channel images'''
* '''Images:''' Select folder selection, check 'yes' to processing all image files in that location 
* '''Metadata:''' Check 'no' to extract metadata from file/paths, and 'no' to info in csv. 
* '''NamesAndTypes:''' Check 'no' to defining relationships between channels, and then name the single channel 
* '''Groups:''' Check 'no' to defining groups

==== Resultant outputs and displays ==== 
* Files produced when running a CP pipeline:
** Plain pipeline file with settings (.cp): Text
** Plain pipeline file with settings and image set listing (.cpi): Text (csv). A text file is created upon running the pipeline (or upon hitting a button within the module) that can be stored/shared/viewed outside of CP and can be loaded by Images in the future if desired. 
*** Using plain-text csv may lead to large .cpi files (e.g., ~330k image set list csv was ~100MB) , but if it's prohibitive or readability is not useful, we will use binary compression instead.
** Output file (.cpo): Includes all the information in the above plus measurements
*** A .cpo file will just be an .h5 file with a different extension so that dbl-clicking it will allow CP to open it.
* We can write a file (.html?) for debugging purposes. Lee is concerned about debugging these new modules, particularly with their many complicated interactions.
** If we provide a verbose but readable and navigable log of what each module is doing, we can allow the user to do more of their own debugging, and make it easier for us when they can't manage to fix problems on their own.
** Provide a dynamic display of:
*** Every file we saw while walking the source directories, marking every file removed for not matching filters.
*** Every image extracted from the remaining files, marking images removed for not matching image/metadata filters.
*** All the metadata extracted from filenames for every image.
*** All the channel assignments
*** Every imageset created.
*** All the rules that resulted in this process, at appropriate points.
** The user can see what was found, what was extracted, why each file was grouped as it was, etc.  
*** If we cache the image set lists in a separate file, rather than the .HDF5, it should be in a format like this (HTML, not XML, and not .CSV).  
*** If we store them in the .HDF5, we should add to each of Images, Metadata, NamesAndTypes, Groups an HTML panel (as a new Settings object type: cps.Feedback, perhaps?) with the relevant information, so the user can see it easily, along with a right-click menu to allow the user to save the html in a file.

=== Take similar approach for Export modules ===
* '''Plan:''' In parallel manner to the refashioning of the Load modules, the Export modules (to spreadsheet, database, etc) should be combined into one and placed at the end of the pipeline, replacing the default output folder in the process.  SaveImages probably needs similar attention.

=== Other UI improvements/wish list ===
==== '''Problem:''' Choosing settings for modules in CellProfiler can be overwhelming for new users ====
* Ref. user requests [http://cellprofiler.org/forum/viewtopic.php?f=16&t=1329#p5940 here], [http://cellprofiler.org/forum/viewtopic.php?f=14&t=1328#p5288 here] and [http://cellprofiler.org/forum/viewtopic.php?f=14&t=1328#p5377 here]
* '''Plan:''' Add module test modes and simplified views
** Allow modules to have certain settings marked as advanced, so that users can toggle between a simple and advanced view of the settings within a module. Settings will be marked as advanced (or not) by default for a particular module but a user can also change the 'advanced' status of a setting within a module in a pipeline and that status will be saved with the pipeline.  
** This enables creating simple pipelines with only a few visible settings (with the remaining advanced settings still readily available).This is useful for giving pipelines to users in which only a few module settings need to be changed for a new assay, so we can hide the settings that are not relevant.
*** We agreed to a format in which successive module settings can be collapsed into one line by pressing either a "-" or open eyeball to the right, or a down-facing triangle on the left ; pressing this button would change the icon to a "+", a closed eyeball, or a right-facing triangle respectively. We were undecided as to whether short-text indicating what the collapsed settings were should be provided as well (probably located on the same line).
** Create interactive test modes specific to particular modules
** Rely on [http://www.comp.leeds.ac.uk/scsajp/applications/paramorama/index.html Paramorama] for an intense test mode that works for all modules. 
** Perhaps adapt Paramorama to accept ground truth and tell user which settings most closely match the ground truth.

==== '''Problem:''' Current pipeline view renders module inputs and outputs somewhat obscure for new users ====
* '''Plan: '''Create a visual programming view. Biologists love visual programming software like Pipeline Pilot and KNIME; this format eases understanding of what inputs and outputs are required.<br>
*:'''We have decided NOT to solve this problem. Dependency graphs show that this approach becomes hairy even for simple pipelines.'''
** Create a new visual programming view, where modules are nodes that can be connected based on inputs and outputs. 
** Allow toggling between traditional pipeline view and new visual programming view.

==== '''Problem:''' Need a more sensible visual model for module output display ====
* Don't use matplotlib to display images, it's too slow and eats too much memory
* Two use cases:
*# User wants to see 2 windows side-by-side for comparison
*# User wants to merge all displays into one UI
* '''Option 1'''
** User picks images and objects to watch as pipeline progresses
** Rather than opening multiple display windows, just one is opened with the ability to navigate to different steps and outputs of the pipeline.
**:[[Display_window_mockup.png]]
** UI lets user composite images and objects (e.g. DNA channel is blue, Actin is red, display nucleus and cell object outlines)
*'''Option 2'''
** The panel currently known as the settings panel has two tabs: left = Settings; right = Results
** The results tab shows, for the selected module, what is currently the contents of the module display window.  
** Users can switch between the two tabs or can pop one out (most likely, the results tab), which would give the functionality described in Option 1 above.
** Individual modules' results windows should be undockable as well, so users can view the results of two different modules side by side.

==== '''Problem:''' Make UI navigation easier/clearer for first-time users ====
'''Plan:''' We will switch to a tabbed format similar to that shown below:
[[CP_tabbed_view.png|500px]]
* Tabs
** '''Recent:''' Shows selectable list of recently opened pipelines
** '''Load existing:''' Browse to pipeline located on hard drive or via http.
** '''Create:''' Create new pipeline from scratch; "sticky" modules above are pre-loaded/visible.
** '''Example:''' Similar to Recent, but contains selectable list of example pipelines from [http://www.cellprofiler.org/examples.shtml webpage].
** '''Welcome:''' Intro screen similar to what is used currently.
* Upon 1st-time use of CP, the Welcome tab will be active, with the option of dismissing it.
* Upon successive uses, the Recent tab will be active.

==== '''Problem:'''  Regular expressions for metadata extraction/file matching are hard to understand for novice users ====
Ref. forum posts [http://cellprofiler.org/forum/viewtopic.php?f=14&t=1328#p5288 here], [http://cellprofiler.org/forum/viewtopic.php?f=14&t=1328#p5325 here], [http://cellprofiler.org/forum/viewtopic.php?f=14&t=1328#p5377 here] and [http://cellprofiler.org/forum/viewtopic.php?f=16&t=1329#p5940 here].<br>
'''Plan:''' Provide user with regexp builder for pattern matching of filenames/paths
* Vebjorn: Use a builder: http://txt2re.com/
* Lee: Line up a bunch of example files and try to find the smallest edit distance between each. Use that information to discern a pattern of variability between the files to find the fields that need to be extracted.
* Ray: Keep a list of perviously used regexps (in the user preferences), and present them to the user ordered by some heuristic like # of of metadata fields extracted * fraction of images matched.
* Lean on BioFormats to knows the naming conventions/channel IDs for some microscopes and will extract metadata using those convention
'''When to implement:''' Consider this issue later, after Image module is built.

==== '''Problem:'''  Users are sometimes disoriented when skimming through their list of modules in a pipeline ====
'''Plan:''' Allow for addition of visual headers/dividers + notes between modules in pipeline window, like this (ref. user suggestion [http://cellprofiler.org/forum/viewtopic.php?f=16&t=1329#p5940 here]):
 -- Setup
 LoadImages
 IllumCorrectApply 
 -- Find & measure Nuclei
 IdentifyPrimary 
 MeasureObjectAreaShape
* Add a "Add separator" to the right-click context menu in pipeline panel. Doing so will insert a left-justfied dark line with an edit box initialized with "Type here." 
**This can be implemented as a "fake" module so as not to break the current moduleview model. The settings view will be a single setting allowing the user to edit the separator text.
'''When to implement:''' Nicety, not a high priority.

===='''Problem:''' Skip selected modules temporarily (e.g., saving images, object tracking)  ====
Ref. user request [http://cellprofiler.org/forum/viewtopic.php?f=14&t=1328#p6130 here]
'''Plan:''' Allow user to disable/enable module from right-click context module on module name. Gray out a disabled module, and treat it as if it were absent; let the user handle things if down-stream modules complain/warn if dependencies lost.
'''When to implement:''' Not a high priority, but should be easy.

==== '''Problem:''' Users have trouble finding which module generated a particular output image or object. ====
'''Plan:''' Create more informative image/object display
* Discreetly highlight the module when the user mouses over the image/object subscriber
** Ray says: This is going to be difficult or impossible on the Mac, at least via WX, and not that nice on Windows, even (it will have to be via the idle event, I think).
* Display the originating module as a display next to the drop-down menu.
* Decided not to display the module number to the left of the module in the pipeline view.
'''When to implement:''' Implemented by Ray in ''more-navigable-subscribers'' branch

==== '''Problem:''' Re-use of image names ====
User ostensibly do this to save memory. This is not a big deal, except in test mode, when things break down.
'''Plan:'''  Better handling of re-use of image names in pipeline. Do one of the following
# (a) Warning to reuse names, (b) deprecate reusing names (possibly indefinitely), (c) fix the test mode bug above
# (a) Error to reuse names (b) make pipeline.load() fix up old pipelines that reuse names
* Decided to NOT error/warn and assume the user knows what they are doing.
* However, the root cause of memory issues should be dealt with. Images should be cleared when their last subscriber is done (except in test mode), allowing us to dispense with ConserveMemory
* If test mode causes weirdness, that's OK.
* Note that objects currently throw an error if the name is re-used, so it's probably best to make image/object behavior consistent. 

==== '''Problem:''' Automatically generate a document that can be used to produce publication-ready figures or hand to a collaborator as a ready-made pipeline tutorial====
* '''Plan:''' Generate a nicely typeset document that describes the pipeline (one section per module), including the images from one cycle as examples.
** Table containing all the settings in small text.
**Exclude modules where the eye is turned off.
** Ideally an editable document. Maybe even a Word document, if we can't think of a better format.
** Suitable for including in the supplement of a publication, or for showing to collaborators in order to explain what is going on.
** Also save all the images from one cycle as individual files.
'''When to implement''': Not a high demand, so indefinite future. Up for grabs by a motivated programmer.

==== '''Problem:''' Image previewer to assess images before starting image assay development ====
* It's possible to do this in CPA but that's an extra step we'd rather not do.
* '''Plan:''' 
** Make use of thumbnails (if they exist) and show them in Images and/or NamesAndTypes
** Double-clicking on image in Images opens the image, along with back/forward arrow buttons to browse images, show index into file list (see [http://www.irfanview.com/ IrfanView] in Windows for an example). 
* Also see [http://dev.broadinstitute.org/imaging/privatewiki/index.php/2008_05_16_Image_Viewing_Tools%2C_Nieland-RNAi_platform-Thomas_Nieland_%28Broad_Platform%29 here] for an example project (private wiki)
*'''When to implement:''' Should be implemented as part of Images module.

== New features ==

* Improve TrackObjects
** 3-d segmentation within the scope of TrackObjects
** Amber Jolly's code for TrackObjects
*** IAD checkin (Oct): Doesn't seem too different from LAP ([http://dev.broadinstitute.org/imaging/privatewiki/index.php/David/Anne_update#2011.10.27_(Th) wiki]); not much enthusiasm for incorporating 
** Representation/visualization of results of TrackObjects (Rupinder Singh's work)
** Mechanism for manually editing results of TrackObjects 

* Support ijv labeling in all modules (overlapping worms)

* Improve machine-learning segmentation algorithms and interfaces
** Lee's eigentexture improvements.  Also look into NNMF, dictionary learning.
** example from scikit [http://venefrombucharest.wordpress.com/2011/09/19/dictionary-learning-in-scikit-learn-0-9/]

* Create new algorithms for worms (especially on agar)

* If we switch to git, we need to figure out how to use git-hash based version checking.  Or just start hardcoding in versions.
** For batch profiler, read the GIT hash or SVN:ID from the pipeline and either find or build the appropriate CellProfiler from github:CellProfiler.
*** Also store 12-digit timestamp.
** For compiled versions, display a "nice" version number, starting at "2.0.0"
** Compare pipelines and CP versions with 12-digit timestamp, but try to display more friendly information.

* out-of-order and on-demand-processing - modules should be explicit about order of processing (e.g., TrackObjects needs image N to finish before N+1). 
** This is necessary for multiprocessing and distributed processing to function correctly.

* Various issues in this [https://docs.google.com/document/d/1ed7kdI8L1RWWp8yrYSD0lOmK-NBiVUOB_9AUQT3SWI0/edit?hl=en_US# document] might be considered.  The bottom became something of a dumping ground for future changes.

== Ongoing work ==
* Fix bugs and implement feature requests that are interesting, broadly useful, or at least not time-consuming (Lee)
* Release versions of CellProfiler as needed'' (next release to include worm toolbox improvements)'' (Lee)
* Track ImageJ 2.0 development so CP does not get out of synch (Lee)