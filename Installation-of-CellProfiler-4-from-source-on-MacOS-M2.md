# Prior to the steps outlined below. All instances of '/opt/anaconda3/*' were removed including 'anaconda3/' and reinstalled. This served to revert conda to default environment

`cho@wm69b-5d7 Applications % /usr/sbin/softwareupdate --install-rosetta --agree-to-license  `
By using the agreetolicense option, you are agreeing that you have run this tool with the license only option and have read and agreed to the terms.
If you do not agree, press CTRL-C and cancel this process immediately.
2025-07-10 13:57:39.021 softwareupdate[60578:943250] Package Authoring Error: 082-44576: Package reference com.apple.pkg.RosettaUpdateAuto is missing installKBytes attribute
Install of Rosetta 2 finished successfully

`cho@wm69b-5d7 Applications % if arch -x86_64 uname -m >/dev/null 2>&1; then`
  `echo "Rosetta is installed"`
`else`
  `echo "Rosetta is NOT installed"`
`fi`

Rosetta is installed


`cho@wm69b-5d7 Applications % pgrep oahd && echo "oahd running → Rosetta loaded"`

1131
oahd running → Rosetta loaded

`cho@wm69b-5d7 Applications % arch -x86_64 /bin/zsh`
`(base) cho@wm69b-5d7 Applications % brew install gcc`
==> Downloading https://formulae.brew.sh/api/formula.jws.json
==> Downloading https://formulae.brew.sh/api/cask.jws.json
Error: Cannot install under Rosetta 2 in ARM default prefix (/opt/homebrew)!
To rerun under ARM use:
    arch -arm64 brew install ...
To install under x86_64, install Homebrew into /usr/local.


## Following steps were executed
* Open Applications → Utilities.
* Right-click on Terminal.app → Get Info.
* Check Open using Rosetta and close the dialog 
## Now, close all terminal windows, and open again (as open with Rosetta is enabled)

`(base) cho@wm69b-5d7 /Applications % sudo arch -x86_64 /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"`

Password:
==> Checking for `sudo` access (which may request your password)...
Don't run this as root!
`(base) cho@wm69b-5d7 /Applications % conda config --env --set subdir osx-64`
`(base) cho@wm69b-5d7 /Applications % conda env list             `                                                                                      

# conda environments:
#
base                 * /opt/anaconda3

`(base) cho@wm69b-5d7 /Applications % mkdir cpBuild `
`(base) cho@wm69b-5d7 /Applications % cd cpBuild `
`(base) cho@wm69b-5d7 cpBuild % nano environment.yml`
`(base) cho@wm69b-5d7 cpBuild % cat environment.yml`
name: cellprofiler-src
channels:
  - conda-forge
  - defaults
dependencies:
  - python=3.8
  - python.app
  - h5py
  - mysqlclient
  - pillow
  - numpy<1.24
  - cxx-compiler        # installs Clang on macOS (ARM & Intel) :contentReference[oaicite:2]{index=2}
  - openjdk             # Java 17 for javabridge :contentReference[oaicite:3]{index=3}
  - pip
  - pip:
    - typeguard==2.12.1

`(base) cho@wm69b-5d7 cpBuild % pwd`
/Applications/cpBuild

`(base) cho@wm69b-5d7 cpBuild % conda env create -f environment.yml`

Collecting package metadata (repodata.json): done
Solving environment: done

Downloading and Extracting Packages:
                                                                                                                                                               
Preparing transaction: done                                                                                                                                    
Verifying transaction: done                                                                                                                                    
Executing transaction: done                                                                                                                                    
Installing pip dependencies: | Ran pip subprocess with arguments:                                                                                              
['/opt/anaconda3/envs/cellprofiler-src/bin/python', '-m', 'pip', 'install', '-U', '-r', '/Applications/cpBuild/condaenv.am4jb6q3.requirements.txt', '--exists-action=b']                                                                                                                                                      
Pip subprocess output:                                                                                                                                         
Collecting typeguard==2.12.1 (from -r /Applications/cpBuild/condaenv.am4jb6q3.requirements.txt (line 1))                                                       
  Downloading typeguard-2.12.1-py3-none-any.whl.metadata (3.6 kB)                                                                                              
Downloading typeguard-2.12.1-py3-none-any.whl (17 kB)                                                                                                          
Installing collected packages: typeguard                                                                                                                       
Successfully installed typeguard-2.12.1                                                                                                                        
                                                                                                                                                               
done                                                                                                                                                           
#                                                                                                                                                              
# To activate this environment, use                                                                                                                            
#                                                                                                                                                              
#     $ conda activate cellprofiler-src                                                                                                                        
#                                                                                                                                                              
# To deactivate an active environment, use                                                                                                                     
#                                                                                                                                                              
#     $ conda deactivate                                                                                                                                       
                                                                                                                                                               
`(base) cho@wm69b-5d7 cpBuild % conda env list    `                     

# conda environments:
#
base                 * /opt/anaconda3
cellprofiler-src       /opt/anaconda3/envs/cellprofiler-src

`(base) cho@wm69b-5d7 cpBuild % conda activate cellprofiler-src`

`(cellprofiler-src) cho@wm69b-5d7 cpBuild % git clone https://github.com/CellProfiler/CellProfiler.git ~/CellProfiler`

Cloning into '/Users/cho/CellProfiler'...
remote: Enumerating objects: 108410, done.
remote: Counting objects: 100% (2647/2647), done.
remote: Compressing objects: 100% (800/800), done.
remote: Total 108410 (delta 2187), reused 1975 (delta 1847), pack-reused 105763 (from 2)
Receiving objects: 100% (108410/108410), 168.20 MiB | 3.84 MiB/s, done.
Resolving deltas: 100% (86208/86208), done.
`(cellprofiler-src) cho@wm69b-5d7 cpBuild % ls`
environment.yml

`(cellprofiler-src) cho@wm69b-5d7 cpBuild % cd ~/CellProfiler `
`(cellprofiler-src) cho@wm69b-5d7 CellProfiler % ls`
CITATION	CONTRIBUTING.md	docs		flake.nix	mypy.ini	pixi.lock	pytest.ini	scripts		tests
CONDUCT		distribution	flake.lock	LICENSE		nix		pixi.toml	README.md	sr


`(cellprofiler-src) cho@wm69b-5d7 CellProfiler % pip install -e .`

Obtaining file:///Users/cho/CellProfiler
ERROR: file:///Users/cho/CellProfiler does not appear to be a Python project: neither 'setup.py' nor 'pyproject.toml' found.

(cellprofiler-src) cho@wm69b-5d7 CellProfiler % git tag

0c7fb94
2.0.0
2.1.0
2.1.0.Beta_1
2.1.0.Beta_1a
2.1.0.Beta_1b
2.1.0.Beta_2a.linux.2
2.1.0.Beta_2a.linux.3
2.1.0.Beta_2a.ljosa.1
2.1.0.rc1
2.1.0.rc10
2.1.0.rc11
2.1.0.rc12
2.1.0.rc14
2.1.0.rc2
2.1.0.rc3
2.1.0.rc4
2.1.0.rc5
2.1.0.rc6
2.1.0.rc7
2.1.0.rc8
2.1.0.rc9
2.1.1
2.1.1-docker
2.1.1-janssen1
2.1.1.rc1
2.1.1.rc2
2.1.1.rc3
2.1.1.rc4
2.1.2-SNAPSHOT
2.2.0
2.2.0-PR.1
4.0.0rc6
CellProfiler_2.1.0.Beta_2a
post-monorepo
pre-monorepo-head-core
pre-monorepo-head-cp
pre-monorepo-head-dist
release_10997
release_11710
release_svn_10997
v2.2.1
v2.2.2
v2.3.0
v2.3.1
v3.0.0
v3.0.0rc3
v3.0.0rc4
v3.0.0rc5
v3.0.0rc7
v3.1.0
v3.1.1
v3.1.2
v3.1.3
v3.1.4
v3.1.5
v3.1.6
v3.1.7
v3.1.8
v3.1.9
v4.0.0
v4.0.0rc1
v4.0.0rc10
v4.0.0rc11
v4.0.0rc12
v4.0.0rc2
v4.0.0rc3
v4.0.0rc4
v4.0.0rc5
v4.0.0rc7
v4.0.0rc9
v4.0.1
v4.0.2
v4.0.3
v4.0.4
v4.0.5
v4.0.6
v4.0.7
v4.1.0
v4.1.1
v4.1.2
v4.1.3
v4.2.0
v4.2.1
v4.2.2rc1
v4.2.2rc2
v4.2.2rc3
v4.2.2rc4
v4.2.2rc5
v4.2.3
v4.2.3rc1
v4.2.4
v4.2.5
v4.2.6
v4.2.6rc1
v4.2.6rc2
v4.2.6rc3
v4.2.6rc4
v4.2.6rc5
v4.2.7
v4.2.7rc1
v4.2.8
v5.0.0.dev


`(cellprofiler-src) cho@wm69b-5d7 CellProfiler % git checkout tags/v4.2.8 -b release-4.2.8`
Switched to a new branch 'release-4.2.8'
`(cellprofiler-src) cho@wm69b-5d7 CellProfiler % ls`
cellprofiler	CONDUCT		docs		MANIFEST.in	pyproject.toml	setup.cfg	tests
CITATION	CONTRIBUTING.md	LICENSE		plugins		README.md	setup.py
`(cellprofiler-src) cho@wm69b-5d7 CellProfiler % pwd             `
/Users/cho/CellProfiler
`(cellprofiler-src) cho@wm69b-5d7 CellProfiler % pip install -e .`


Obtaining file:///Users/cho/CellProfiler
  Installing build dependencies ... done
  Checking if build backend supports build_editable ... done
  Getting requirements to build editable ... done
  Installing backend dependencies ... done
  Preparing editable metadata (pyproject.toml) ... done
Collecting boto3>=1.12.28 (from CellProfiler==4.2.8)
  Downloading boto3-1.37.38-py3-none-any.whl.metadata (6.7 kB)
Collecting cellprofiler-core==4.2.8 (from CellProfiler==4.2.8)
  Using cached cellprofiler_core-4.2.8-py3-none-any.whl.metadata (1.2 kB)
Collecting centrosome<1.3,>=1.2.3 (from CellProfiler==4.2.8)
  Downloading centrosome-1.2.3-cp38-cp38-macosx_10_9_x86_64.whl.metadata (1.3 kB)
Collecting docutils==0.15.2 (from CellProfiler==4.2.8)
  Using cached docutils-0.15.2-py3-none-any.whl.metadata (2.6 kB)
Collecting h5py<4,~=3.6.0 (from CellProfiler==4.2.8)
  Downloading h5py-3.6.0-cp38-cp38-macosx_10_9_x86_64.whl.metadata (1.9 kB)
Collecting imageio>=2.5 (from CellProfiler==4.2.8)
  Downloading imageio-2.35.1-py3-none-any.whl.metadata (4.9 kB)
Collecting inflect<7,>=2.1 (from CellProfiler==4.2.8)
  Using cached inflect-6.2.0-py3-none-any.whl.metadata (21 kB)
Collecting Jinja2>=2.11.2 (from CellProfiler==4.2.8)
  Using cached jinja2-3.1.6-py3-none-any.whl.metadata (2.9 kB)
Collecting joblib>=0.13 (from CellProfiler==4.2.8)
  Downloading joblib-1.4.2-py3-none-any.whl.metadata (5.4 kB)
Collecting mahotas>=1.4 (from CellProfiler==4.2.8)
  Downloading mahotas-1.4.18-cp38-cp38-macosx_10_9_x86_64.whl.metadata (14 kB)
Collecting matplotlib<4,>=3.1.3 (from CellProfiler==4.2.8)
  Downloading matplotlib-3.7.5-cp38-cp38-macosx_10_12_x86_64.whl.metadata (5.7 kB)
Collecting mysqlclient==1.4.6 (from CellProfiler==4.2.8)
  Using cached mysqlclient-1.4.6.tar.gz (85 kB)
  Preparing metadata (setup.py) ... done
Requirement already satisfied: numpy>=1.20.1 in /opt/anaconda3/envs/cellprofiler-src/lib/python3.8/site-packages (from CellProfiler==4.2.8) (1.23.5)
Requirement already satisfied: Pillow>=7.1.0 in /opt/anaconda3/envs/cellprofiler-src/lib/python3.8/site-packages (from CellProfiler==4.2.8) (10.4.0)
Collecting prokaryote==2.4.4 (from CellProfiler==4.2.8)
  Using cached prokaryote-2.4.4.tar.gz (84.2 MB)
  Preparing metadata (setup.py) ... done
Collecting python-bioformats<5,>=4.0.7 (from CellProfiler==4.2.8)
  Using cached python_bioformats-4.1.0-py3-none-any.whl.metadata (1.7 kB)
Collecting python-javabridge<5,>=4.0.3 (from CellProfiler==4.2.8)
  Using cached python_javabridge-4.0.4.tar.gz (1.3 MB)
  Installing build dependencies ... done
  Getting requirements to build wheel ... done
  Preparing metadata (pyproject.toml) ... done
Collecting pyzmq~=22.3 (from CellProfiler==4.2.8)
  Downloading pyzmq-22.3.0-cp38-cp38-macosx_10_9_x86_64.whl.metadata (5.0 kB)
Collecting sentry-sdk==0.18.0 (from CellProfiler==4.2.8)
  Using cached sentry_sdk-0.18.0-py2.py3-none-any.whl.metadata (2.5 kB)
Collecting requests>=2.22 (from CellProfiler==4.2.8)
  Using cached requests-2.32.4-py3-none-any.whl.metadata (4.9 kB)
Collecting scipy==1.9.0 (from CellProfiler==4.2.8)
  Downloading scipy-1.9.0-cp38-cp38-macosx_12_0_universal2.macosx_10_9_x86_64.whl.metadata (2.2 kB)
Collecting scikit-image==0.18.3 (from CellProfiler==4.2.8)
  Downloading scikit_image-0.18.3-cp38-cp38-macosx_10_9_x86_64.whl.metadata (7.9 kB)
Collecting scikit-learn<1,>=0.20 (from CellProfiler==4.2.8)
  Downloading scikit_learn-0.24.2-cp38-cp38-macosx_10_13_x86_64.whl.metadata (9.8 kB)
Collecting six (from CellProfiler==4.2.8)
  Using cached six-1.17.0-py2.py3-none-any.whl.metadata (1.7 kB)
Collecting tifffile<2022.4.22 (from CellProfiler==4.2.8)
  Downloading tifffile-2022.4.8-py3-none-any.whl.metadata (26 kB)
Collecting wxPython<5,>=4.1.0 (from CellProfiler==4.2.8)
  Downloading wxPython-4.2.2-cp38-cp38-macosx_12_0_x86_64.whl.metadata (3.0 kB)
Collecting psutil>=5.7.0 (from cellprofiler-core==4.2.8->CellProfiler==4.2.8)
  Downloading psutil-7.0.0-cp36-abi3-macosx_10_9_x86_64.whl.metadata (22 kB)
Collecting networkx>=2.0 (from scikit-image==0.18.3->CellProfiler==4.2.8)
  Downloading networkx-3.1-py3-none-any.whl.metadata (5.3 kB)
Collecting PyWavelets>=1.1.1 (from scikit-image==0.18.3->CellProfiler==4.2.8)
  Downloading PyWavelets-1.4.1-cp38-cp38-macosx_10_13_x86_64.whl.metadata (1.9 kB)
Collecting urllib3>=1.10.0 (from sentry-sdk==0.18.0->CellProfiler==4.2.8)
  Downloading urllib3-2.2.3-py3-none-any.whl.metadata (6.5 kB)
Collecting certifi (from sentry-sdk==0.18.0->CellProfiler==4.2.8)
  Downloading certifi-2025.7.9-py3-none-any.whl.metadata (2.4 kB)
Collecting botocore<1.38.0,>=1.37.38 (from boto3>=1.12.28->CellProfiler==4.2.8)
  Downloading botocore-1.37.38-py3-none-any.whl.metadata (5.7 kB)
Collecting jmespath<2.0.0,>=0.7.1 (from boto3>=1.12.28->CellProfiler==4.2.8)
  Using cached jmespath-1.0.1-py3-none-any.whl.metadata (7.6 kB)
Collecting s3transfer<0.12.0,>=0.11.0 (from boto3>=1.12.28->CellProfiler==4.2.8)
  Downloading s3transfer-0.11.5-py3-none-any.whl.metadata (1.7 kB)
Collecting deprecation (from centrosome<1.3,>=1.2.3->CellProfiler==4.2.8)
  Downloading deprecation-2.1.0-py2.py3-none-any.whl.metadata (4.6 kB)
Collecting contourpy<1.2.0 (from centrosome<1.3,>=1.2.3->CellProfiler==4.2.8)
  Downloading contourpy-1.1.1-cp38-cp38-macosx_10_9_x86_64.whl.metadata (5.9 kB)
Collecting pydantic>=1.9.1 (from inflect<7,>=2.1->CellProfiler==4.2.8)
  Downloading pydantic-2.10.6-py3-none-any.whl.metadata (30 kB)
Collecting typing-extensions (from inflect<7,>=2.1->CellProfiler==4.2.8)
  Using cached typing_extensions-4.13.2-py3-none-any.whl.metadata (3.0 kB)
Collecting MarkupSafe>=2.0 (from Jinja2>=2.11.2->CellProfiler==4.2.8)
  Downloading MarkupSafe-2.1.5-cp38-cp38-macosx_10_9_x86_64.whl.metadata (3.0 kB)
Collecting cycler>=0.10 (from matplotlib<4,>=3.1.3->CellProfiler==4.2.8)
  Using cached cycler-0.12.1-py3-none-any.whl.metadata (3.8 kB)
Collecting fonttools>=4.22.0 (from matplotlib<4,>=3.1.3->CellProfiler==4.2.8)
  Downloading fonttools-4.57.0-cp38-cp38-macosx_10_9_x86_64.whl.metadata (102 kB)
Collecting kiwisolver>=1.0.1 (from matplotlib<4,>=3.1.3->CellProfiler==4.2.8)
  Downloading kiwisolver-1.4.7-cp38-cp38-macosx_10_9_x86_64.whl.metadata (6.3 kB)
Collecting packaging>=20.0 (from matplotlib<4,>=3.1.3->CellProfiler==4.2.8)
  Using cached packaging-25.0-py3-none-any.whl.metadata (3.3 kB)
Collecting pyparsing>=2.3.1 (from matplotlib<4,>=3.1.3->CellProfiler==4.2.8)
  Downloading pyparsing-3.1.4-py3-none-any.whl.metadata (5.1 kB)
Collecting python-dateutil>=2.7 (from matplotlib<4,>=3.1.3->CellProfiler==4.2.8)
  Using cached python_dateutil-2.9.0.post0-py2.py3-none-any.whl.metadata (8.4 kB)
Collecting importlib-resources>=3.2.0 (from matplotlib<4,>=3.1.3->CellProfiler==4.2.8)
  Downloading importlib_resources-6.4.5-py3-none-any.whl.metadata (4.0 kB)
Collecting future>=0.18.2 (from python-bioformats<5,>=4.0.7->CellProfiler==4.2.8)
  Using cached future-1.0.0-py3-none-any.whl.metadata (4.0 kB)
Collecting charset_normalizer<4,>=2 (from requests>=2.22->CellProfiler==4.2.8)
  Downloading charset_normalizer-3.4.2-cp38-cp38-macosx_10_9_universal2.whl.metadata (35 kB)
Collecting idna<4,>=2.5 (from requests>=2.22->CellProfiler==4.2.8)
  Using cached idna-3.10-py3-none-any.whl.metadata (10 kB)
Collecting threadpoolctl>=2.0.0 (from scikit-learn<1,>=0.20->CellProfiler==4.2.8)
  Downloading threadpoolctl-3.5.0-py3-none-any.whl.metadata (13 kB)
Collecting urllib3>=1.10.0 (from sentry-sdk==0.18.0->CellProfiler==4.2.8)
  Downloading urllib3-1.26.20-py2.py3-none-any.whl.metadata (50 kB)
Collecting zipp>=3.1.0 (from importlib-resources>=3.2.0->matplotlib<4,>=3.1.3->CellProfiler==4.2.8)
  Downloading zipp-3.20.2-py3-none-any.whl.metadata (3.7 kB)
Collecting annotated-types>=0.6.0 (from pydantic>=1.9.1->inflect<7,>=2.1->CellProfiler==4.2.8)
  Downloading annotated_types-0.7.0-py3-none-any.whl.metadata (15 kB)
Collecting pydantic-core==2.27.2 (from pydantic>=1.9.1->inflect<7,>=2.1->CellProfiler==4.2.8)
  Downloading pydantic_core-2.27.2-cp38-cp38-macosx_10_12_x86_64.whl.metadata (6.6 kB)
Downloading cellprofiler_core-4.2.8-py3-none-any.whl (392 kB)
Downloading docutils-0.15.2-py3-none-any.whl (547 kB)
   ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ 547.6/547.6 kB 9.4 MB/s eta 0:00:00
Downloading scikit_image-0.18.3-cp38-cp38-macosx_10_9_x86_64.whl (13.0 MB)
   ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ 13.0/13.0 MB 13.8 MB/s eta 0:00:00
Downloading scipy-1.9.0-cp38-cp38-macosx_12_0_universal2.macosx_10_9_x86_64.whl (58.1 MB)
   ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ 58.1/58.1 MB 12.9 MB/s eta 0:00:00
Downloading sentry_sdk-0.18.0-py2.py3-none-any.whl (120 kB)
Downloading boto3-1.37.38-py3-none-any.whl (139 kB)
Downloading centrosome-1.2.3-cp38-cp38-macosx_10_9_x86_64.whl (398 kB)
Downloading h5py-3.6.0-cp38-cp38-macosx_10_9_x86_64.whl (3.1 MB)
   ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ 3.1/3.1 MB 20.0 MB/s eta 0:00:00
Downloading imageio-2.35.1-py3-none-any.whl (315 kB)
Downloading inflect-6.2.0-py3-none-any.whl (35 kB)
Using cached jinja2-3.1.6-py3-none-any.whl (134 kB)
Downloading joblib-1.4.2-py3-none-any.whl (301 kB)
Downloading mahotas-1.4.18-cp38-cp38-macosx_10_9_x86_64.whl (1.9 MB)
   ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ 1.9/1.9 MB 19.4 MB/s eta 0:00:00
Downloading matplotlib-3.7.5-cp38-cp38-macosx_10_12_x86_64.whl (7.4 MB)
   ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ 7.4/7.4 MB 20.4 MB/s eta 0:00:00
Downloading python_bioformats-4.1.0-py3-none-any.whl (42.6 MB)
   ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ 42.6/42.6 MB 20.6 MB/s eta 0:00:00
Downloading pyzmq-22.3.0-cp38-cp38-macosx_10_9_x86_64.whl (1.3 MB)
   ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ 1.3/1.3 MB 19.9 MB/s eta 0:00:00
Using cached requests-2.32.4-py3-none-any.whl (64 kB)
Downloading scikit_learn-0.24.2-cp38-cp38-macosx_10_13_x86_64.whl (7.2 MB)
   ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ 7.2/7.2 MB 22.2 MB/s eta 0:00:00
Downloading tifffile-2022.4.8-py3-none-any.whl (180 kB)
Downloading wxPython-4.2.2-cp38-cp38-macosx_12_0_x86_64.whl (30.3 MB)
   ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ 30.3/30.3 MB 16.9 MB/s eta 0:00:00
Using cached six-1.17.0-py2.py3-none-any.whl (11 kB)
Downloading botocore-1.37.38-py3-none-any.whl (13.5 MB)
   ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ 13.5/13.5 MB 22.1 MB/s eta 0:00:00
Downloading certifi-2025.7.9-py3-none-any.whl (159 kB)
Downloading charset_normalizer-3.4.2-cp38-cp38-macosx_10_9_universal2.whl (198 kB)
Downloading contourpy-1.1.1-cp38-cp38-macosx_10_9_x86_64.whl (247 kB)
Using cached cycler-0.12.1-py3-none-any.whl (8.3 kB)
Downloading fonttools-4.57.0-cp38-cp38-macosx_10_9_x86_64.whl (2.3 MB)
   ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ 2.3/2.3 MB 18.5 MB/s eta 0:00:00
Using cached future-1.0.0-py3-none-any.whl (491 kB)
Using cached idna-3.10-py3-none-any.whl (70 kB)
Downloading importlib_resources-6.4.5-py3-none-any.whl (36 kB)
Using cached jmespath-1.0.1-py3-none-any.whl (20 kB)
Downloading kiwisolver-1.4.7-cp38-cp38-macosx_10_9_x86_64.whl (65 kB)
Downloading MarkupSafe-2.1.5-cp38-cp38-macosx_10_9_x86_64.whl (14 kB)
Downloading networkx-3.1-py3-none-any.whl (2.1 MB)
   ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ 2.1/2.1 MB 19.0 MB/s eta 0:00:00
Using cached packaging-25.0-py3-none-any.whl (66 kB)
Downloading psutil-7.0.0-cp36-abi3-macosx_10_9_x86_64.whl (238 kB)
Downloading pydantic-2.10.6-py3-none-any.whl (431 kB)
Downloading pydantic_core-2.27.2-cp38-cp38-macosx_10_12_x86_64.whl (1.9 MB)
   ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ 1.9/1.9 MB 18.2 MB/s eta 0:00:00
Downloading pyparsing-3.1.4-py3-none-any.whl (104 kB)
Using cached python_dateutil-2.9.0.post0-py2.py3-none-any.whl (229 kB)
Downloading PyWavelets-1.4.1-cp38-cp38-macosx_10_13_x86_64.whl (4.3 MB)
   ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ 4.3/4.3 MB 20.0 MB/s eta 0:00:00
Downloading s3transfer-0.11.5-py3-none-any.whl (84 kB)
Downloading threadpoolctl-3.5.0-py3-none-any.whl (18 kB)
Using cached typing_extensions-4.13.2-py3-none-any.whl (45 kB)
Downloading urllib3-1.26.20-py2.py3-none-any.whl (144 kB)
Downloading deprecation-2.1.0-py2.py3-none-any.whl (11 kB)
Downloading annotated_types-0.7.0-py3-none-any.whl (13 kB)
Downloading zipp-3.20.2-py3-none-any.whl (9.2 kB)
Building wheels for collected packages: CellProfiler, mysqlclient, prokaryote, python-javabridge
  Building editable for CellProfiler (pyproject.toml) ... done
  Created wheel for CellProfiler: filename=cellprofiler-4.2.8-0.editable-py3-none-any.whl size=5066 sha256=34acc954e75859e81c19bfae47f7d9fb2625881a543297180ab0997a52db0d02
  Stored in directory: /private/var/folders/xn/vshjn_6129d17m24q172lrdr0000gq/T/pip-ephem-wheel-cache-s4l532i2/wheels/d2/a9/da/d63330cbcff768a4fa969ff8b1d20510c102ada36f09478d95
  Building wheel for mysqlclient (setup.py) ... done
  Created wheel for mysqlclient: filename=mysqlclient-1.4.6-cp38-cp38-macosx_10_13_x86_64.whl size=54348 sha256=fa6e1eeb3d108b25711faf6eccf7da7d6582603897441311722b69726f214eac
  Stored in directory: /Users/cho/Library/Caches/pip/wheels/8a/3c/e6/347e293dbcd62352ee2806f68d624aae821bca7efe0070c963
  Building wheel for prokaryote (setup.py) ... done
  Created wheel for prokaryote: filename=prokaryote-2.4.4-py2.py3-none-any.whl size=84275268 sha256=97593fa5f65dd71912542abcfde0d09a35ccffdacb050c048f7cbb8010e96d76
  Stored in directory: /Users/cho/Library/Caches/pip/wheels/c5/2c/93/807ad1ef93ee55147546d41b93ff71c7df7ca213e5b3a71845
  Building wheel for python-javabridge (pyproject.toml) ... done
  Created wheel for python-javabridge: filename=python_javabridge-4.0.4-cp38-cp38-macosx_10_13_x86_64.whl size=1244206 sha256=8dd49b6bf97f79aa3584f7cee296af6aa8e116618cb7e89f570e0f8daecd1102
  Stored in directory: /Users/cho/Library/Caches/pip/wheels/04/90/aa/cf480988d7bc973f74e6cbe3b43386960809eb41e302789ab5
Successfully built CellProfiler mysqlclient prokaryote python-javabridge
Installing collected packages: mysqlclient, zipp, urllib3, typing-extensions, tifffile, threadpoolctl, six, scipy, pyzmq, PyWavelets, python-javabridge, pyparsing, psutil, prokaryote, packaging, networkx, MarkupSafe, mahotas, kiwisolver, joblib, jmespath, imageio, idna, h5py, future, fonttools, docutils, cycler, contourpy, charset_normalizer, certifi, wxPython, sentry-sdk, scikit-learn, requests, python-dateutil, pydantic-core, Jinja2, importlib-resources, deprecation, annotated-types, pydantic, matplotlib, botocore, scikit-image, s3transfer, inflect, centrosome, boto3, python-bioformats, cellprofiler-core, CellProfiler
  Attempting uninstall: mysqlclient
    Found existing installation: mysqlclient 2.2.4
    Uninstalling mysqlclient-2.2.4:
      Successfully uninstalled mysqlclient-2.2.4
  Attempting uninstall: h5py
    Found existing installation: h5py 3.11.0
    Uninstalling h5py-3.11.0:
      Successfully uninstalled h5py-3.11.0
Successfully installed CellProfiler-4.2.8 Jinja2-3.1.6 MarkupSafe-2.1.5 PyWavelets-1.4.1 annotated-types-0.7.0 boto3-1.37.38 botocore-1.37.38 cellprofiler-core-4.2.8 centrosome-1.2.3 certifi-2025.7.9 charset_normalizer-3.4.2 contourpy-1.1.1 cycler-0.12.1 deprecation-2.1.0 docutils-0.15.2 fonttools-4.57.0 future-1.0.0 h5py-3.6.0 idna-3.10 imageio-2.35.1 importlib-resources-6.4.5 inflect-6.2.0 jmespath-1.0.1 joblib-1.4.2 kiwisolver-1.4.7 mahotas-1.4.18 matplotlib-3.7.5 mysqlclient-1.4.6 networkx-3.1 packaging-25.0 prokaryote-2.4.4 psutil-7.0.0 pydantic-2.10.6 pydantic-core-2.27.2 pyparsing-3.1.4 python-bioformats-4.1.0 python-dateutil-2.9.0.post0 python-javabridge-4.0.4 pyzmq-22.3.0 requests-2.32.4 s3transfer-0.11.5 scikit-image-0.18.3 scikit-learn-0.24.2 scipy-1.9.0 sentry-sdk-0.18.0 six-1.17.0 threadpoolctl-3.5.0 tifffile-2022.4.8 typing-extensions-4.13.2 urllib3-1.26.20 wxPython-4.2.2 zipp-3.20.2
`(cellprofiler-src) cho@wm69b-5d7 CellProfiler % pip show cellprofiler`

Name: CellProfiler
Version: 4.2.8
Summary: 
Home-page: https://github.com/CellProfiler/CellProfiler
Author: cellprofiler-dev
Author-email: cellprofiler-dev@broadinstitute.org
License: BSD
Location: /opt/anaconda3/envs/cellprofiler-src/lib/python3.8/site-packages
Editable project location: /Users/cho/CellProfiler
Requires: boto3, cellprofiler-core, centrosome, docutils, h5py, imageio, inflect, Jinja2, joblib, mahotas, matplotlib, mysqlclient, numpy, Pillow, prokaryote, python-bioformats, python-javabridge, pyzmq, requests, scikit-image, scikit-learn, scipy, sentry-sdk, six, tifffile, wxPython
Required-by: 


`(cellprofiler-src) cho@wm69b-5d7 CellProfiler % python -c "import cellprofiler_core; print(cellprofiler_core.__version__)"`

4.2.8
`(cellprofiler-src) cho@wm69b-5d7 CellProfiler % ls`
cellprofiler	CONDUCT		docs		MANIFEST.in	pyproject.toml	setup.cfg	tests
CITATION	CONTRIBUTING.md	LICENSE		plugins		README.md	setup.py



`(cellprofiler-src) cho@wm69b-5d7 CellProfiler % pythonw -m cellprofiler`
/Users/cho/CellProfiler/cellprofiler/__main__.py:17: DeprecationWarning: pkg_resources is deprecated as an API. See https://setuptools.pypa.io/en/latest/pkg_resources.html
  import pkg_resources
02:30:21 PM: Debug: Adding duplicate image handler for 'Windows bitmap file'
02:30:21 PM: Debug: Adding duplicate animation handler for '1' type
02:30:21 PM: Debug: Adding duplicate animation handler for '2' type

### At this point the cell profiler is running





