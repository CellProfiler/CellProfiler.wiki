The following commands successfully installed Cellprofiler into an up to date Arch Linux system in January 2024. This guide assumes you have an AUR helper such as yay installed - if not see https://github.com/Jguer/yay.

At this time, Arch ships with the most recent python version (3.11), however this is not supported yet by Cellprofiler. We need to install an earlier version of Python - 3.8 (tested, working) or 3.9 (not tested but believed to be working).

We also need an up to day java JDK development environment - make sure to install the full JDK, the JRE is not enough as it doesn't contain the javac compiler required to build the python-javabridge cellprofiler dependency.

yay jdk-openjdk

yay python38

python3.8 -m venv cellprofiler

source cellprofiler/bin/activate

pip install numpy wheel

pip install cellprofiler

Run the program with cellprofilerThe following commands successfully installed Cellprofiler into an up to date Arch Linux system in January 2024. This guide assumes you have an AUR helper such as yay installed - if not see https://github.com/Jguer/yay.

At this time, Arch ships with the most recent python version (3.11), however this is not supported yet by Cellprofiler. We need to install an earlier version of Python - 3.8 (tested, working) or 3.9 (not tested but believed to be working).

We also need an up to day java JDK development environment - make sure to install the full JDK, the JRE is not enough as it doesn't contain the javac compiler required to build the python-javabridge cellprofiler dependency.

`yay jdk-openjdk`

`yay python38`

`python3.8 -m venv cellprofiler`

`source cellprofiler/bin/activate`

`pip install numpy wheel`

`pip install cellprofiler`

Run the program with

`cellprofiler`