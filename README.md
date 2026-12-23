# Maize tassel and rice panicle detection

**Which component mattered most for detecting maize tassels and rice panicles?** My undergraduate project combined multi-scale Retinex with color restoration (MSRCR), fast spatial pyramid pooling (SPPF) and multi-scale channel attention (ECA). I compared the full detector with versions that omit one component at a time.

![Reported mAP50 losses in the two ablation studies](ablation.png)

| Dataset | YOLOv7-tiny mAP50 | Full mAP50 | Without MSRCR | Without SPPF | Without ECA |
|---|---:|---:|---:|---:|---:|
| MTDC · maize | 0.839 | **0.866** | 0.830 | 0.847 | 0.853 |
| DRPD · rice | 0.835 | **0.866** | 0.831 | 0.842 | 0.850 |

Removing MSRCR produced the largest drop on both datasets, **3.6 and 3.5 mAP50 points**. The full detector also used more compute than YOLOv7-tiny. On MTDC the reported cost rose from 13.2 to 14.5 GFLOPs. A deployment decision would also need end-to-end latency including preprocessing.

[Reported metrics](detection.csv) are transcribed from thesis tables 4-2 through 4-5. Blank cells indicate unreported values. These are historical results without a new training run or repeated-seed uncertainty estimates. Related implementation: [TasselELANet](https://github.com/Ye-Sk/TasselELANet).

## Reproduce the analysis

Computes the difference in mAP50 between each ablation and the complete model. The CSV contains reported measurements, so you can check the analysis without training the detector.

Python 3.9+ with the standard library is sufficient.

```bash
python analyze.py
python -m unittest -v
```

[All engineering projects](https://github.com/2339608419/robotics-portfolio)
