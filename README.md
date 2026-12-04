# Naive centroiding of shadows


the code to run is in `./src/naive_error.py` and it requires numpy and matplotlib isntalled, and I make it executable but then the python3 needs to be installed in the usual `/usr/bin/python3` spot.  Otherwise, just run it as `python3 ./src/naive_error.py` and you'll see what you get.  

Quick test just to get a toe in the water.  Started with pen and paper imagining integrals, gave up, reverted to stupid pixel is on/off naive centroid just to see.  When shadow is only few pixels in radius, significant errors show up, e.g. the dx,dy map is not sherical but diamond (square rotated 45 deg) shaped.  dr is likely the wrong metric, since RMSE is 0.03 and the histogram of dr (scaled here by 1000) is peaked around 0.04 (40 in itegers of milli-units).  Instead of being binary valued pixels, I let them carry 2^3 values so that we can let pixels catch partial shadows by sub-dividing the pixels... eventually for a less naive version.


## Dec 3 2026

Added that output to results e.g. 

```bash
./src/naive_error.py >> results.dat
```

Then you can change the `DIM` setting to try different donditions and keep running and exporting.  FYI when `DIM = 1<<10` and higher, this takes some time.  
Then run the perl script over that results to produce seperate `edge_results.dat` and `full_results.dat` that in turn can be `gnuplotted'

![Figure of errors vs. pixel](figures/results.png)
