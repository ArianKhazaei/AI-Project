INDUSTRIAL TROUBLESHOOTING
README PREPARATION REPORT
Date: 2026-12-29 22:22:29

===== PROJECT STRUCTURE =====
Folder PATH listing for volume New Volume
Volume serial number is D867-8038
D:.
|   requirements.txt
|   
+---categories
|   |   evaluation_metrics.csv
|   |   
|   +---category_anchors
|   |       category_anchors.pt
|   |       reference_set.pt
|   |       
|   +---category_assignments
|   |       bottle.pt
|   |       cable.pt
|   |       capsule.pt
|   |       carpet.pt
|   |       grid.pt
|   |       hazelnut.pt
|   |       leather.pt
|   |       metal_nut.pt
|   |       pill.pt
|   |       screw.pt
|   |       tile.pt
|   |       toothbrush.pt
|   |       transistor.pt
|   |       wood.pt
|   |       zipper.pt
|   |       
|   +---detection_heads
|   |   |   evaluation_results.csv
|   |   |   learning_rate_all_heads.png
|   |   |   normal_dataset_index.pt
|   |   |   training_loss_all_heads.png
|   |   |   
|   |   +---bottle
|   |   |       completed.json
|   |   |       final.pt
|   |   |       last_checkpoint.pt
|   |   |       
|   |   +---cable
|   |   |       completed.json
|   |   |       final.pt
|   |   |       last_checkpoint.pt
|   |   |       
|   |   +---capsule
|   |   |       completed.json
|   |   |       final.pt
|   |   |       last_checkpoint.pt
|   |   |       
|   |   +---carpet
|   |   |       completed.json
|   |   |       final.pt
|   |   |       last_checkpoint.pt
|   |   |       
|   |   +---grid
|   |   |       completed.json
|   |   |       final.pt
|   |   |       last_checkpoint.pt
|   |   |       
|   |   +---hazelnut
|   |   |       completed.json
|   |   |       final.pt
|   |   |       last_checkpoint.pt
|   |   |       
|   |   +---leather
|   |   |       completed.json
|   |   |       final.pt
|   |   |       last_checkpoint.pt
|   |   |       
|   |   +---metal_nut
|   |   |       completed.json
|   |   |       final.pt
|   |   |       last_checkpoint.pt
|   |   |       
|   |   +---pill
|   |   |       completed.json
|   |   |       final.pt
|   |   |       last_checkpoint.pt
|   |   |       
|   |   +---screw
|   |   |       completed.json
|   |   |       final.pt
|   |   |       last_checkpoint.pt
|   |   |       
|   |   +---tile
|   |   |       completed.json
|   |   |       final.pt
|   |   |       last_checkpoint.pt
|   |   |       
|   |   +---toothbrush
|   |   |       completed.json
|   |   |       final.pt
|   |   |       last_checkpoint.pt
|   |   |       
|   |   +---transistor
|   |   |       completed.json
|   |   |       final.pt
|   |   |       last_checkpoint.pt
|   |   |       
|   |   +---wood
|   |   |       completed.json
|   |   |       final.pt
|   |   |       last_checkpoint.pt
|   |   |       
|   |   \---zipper
|   |           completed.json
|   |           final.pt
|   |           last_checkpoint.pt
|   |           
|   +---global_features
|   |       bottle.pt
|   |       cable.pt
|   |       capsule.pt
|   |       carpet.pt
|   |       grid.pt
|   |       hazelnut.pt
|   |       leather.pt
|   |       metal_nut.pt
|   |       pill.pt
|   |       screw.pt
|   |       tile.pt
|   |       toothbrush.pt
|   |       transistor.pt
|   |       wood.pt
|   |       zipper.pt
|   |       
|   +---local_features
|   |       bottle.pt
|   |       cable.pt
|   |       capsule.pt
|   |       carpet.pt
|   |       grid.pt
|   |       hazelnut.pt
|   |       leather.pt
|   |       metal_nut.pt
|   |       pill.pt
|   |       screw.pt
|   |       tile.pt
|   |       toothbrush.pt
|   |       transistor.pt
|   |       wood.pt
|   |       zipper.pt
|   |       
|   +---metadata
|   |       bottle.json
|   |       random_projection.pt
|   |       
|   +---projected_features
|   |       bottle.pt
|   |       cable.pt
|   |       capsule.pt
|   |       carpet.pt
|   |       grid.pt
|   |       hazelnut.pt
|   |       leather.pt
|   |       metal_nut.pt
|   |       pill.pt
|   |       screw.pt
|   |       tile.pt
|   |       toothbrush.pt
|   |       transistor.pt
|   |       wood.pt
|   |       zipper.pt
|   |       
|   \---routing
|           routing_index.pt
|           
+---checkpoints
|       bottle_detection_head_best.pt
|       
+---Data
|   |   MVTec-AD.zip
|   |   
|   +---MVTec-AD
|   |   |   .DS_Store
|   |   |   meta.json
|   |   |   
|   |   +---bottle
|   |   |   |   license.txt
|   |   |   |   normal_captions_index.json
|   |   |   |   readme.txt
|   |   |   |   
|   |   |   +---ground_truth
|   |   |   |   +---broken_large
|   |   |   |   |       000_mask.png
|   |   |   |   |       001_mask.png
|   |   |   |   |       002_mask.png
|   |   |   |   |       003_mask.png
|   |   |   |   |       004_mask.png
|   |   |   |   |       005_mask.png
|   |   |   |   |       006_mask.png
|   |   |   |   |       007_mask.png
|   |   |   |   |       008_mask.png
|   |   |   |   |       009_mask.png
|   |   |   |   |       010_mask.png
|   |   |   |   |       011_mask.png
|   |   |   |   |       012_mask.png
|   |   |   |   |       013_mask.png
|   |   |   |   |       014_mask.png
|   |   |   |   |       015_mask.png
|   |   |   |   |       016_mask.png
|   |   |   |   |       017_mask.png
|   |   |   |   |       018_mask.png
|   |   |   |   |       019_mask.png
|   |   |   |   |       
|   |   |   |   +---broken_small
|   |   |   |   |       000_mask.png
|   |   |   |   |       001_mask.png
|   |   |   |   |       002_mask.png
|   |   |   |   |       003_mask.png
|   |   |   |   |       004_mask.png
|   |   |   |   |       005_mask.png
|   |   |   |   |       006_mask.png
|   |   |   |   |       007_mask.png
|   |   |   |   |       008_mask.png
|   |   |   |   |       009_mask.png
|   |   |   |   |       010_mask.png
|   |   |   |   |       011_mask.png
|   |   |   |   |       012_mask.png
|   |   |   |   |       013_mask.png
|   |   |   |   |       014_mask.png
|   |   |   |   |       015_mask.png
|   |   |   |   |       016_mask.png
|   |   |   |   |       017_mask.png
|   |   |   |   |       018_mask.png
|   |   |   |   |       019_mask.png
|   |   |   |   |       020_mask.png
|   |   |   |   |       021_mask.png
|   |   |   |   |       
|   |   |   |   \---contamination
|   |   |   |           000_mask.png
|   |   |   |           001_mask.png
|   |   |   |           002_mask.png
|   |   |   |           003_mask.png
|   |   |   |           004_mask.png
|   |   |   |           005_mask.png
|   |   |   |           006_mask.png
|   |   |   |           007_mask.png
|   |   |   |           008_mask.png
|   |   |   |           009_mask.png
|   |   |   |           010_mask.png
|   |   |   |           011_mask.png
|   |   |   |           012_mask.png
|   |   |   |           013_mask.png
|   |   |   |           014_mask.png
|   |   |   |           015_mask.png
|   |   |   |           016_mask.png
|   |   |   |           017_mask.png
|   |   |   |           018_mask.png
|   |   |   |           019_mask.png
|   |   |   |           020_mask.png
|   |   |   |           
|   |   |   +---test
|   |   |   |   +---broken_large
|   |   |   |   |       000.png
|   |   |   |   |       000.txt
|   |   |   |   |       001.png
|   |   |   |   |       001.txt
|   |   |   |   |       002.png
|   |   |   |   |       002.txt
|   |   |   |   |       003.png
|   |   |   |   |       003.txt
|   |   |   |   |       004.png
|   |   |   |   |       004.txt
|   |   |   |   |       005.png
|   |   |   |   |       005.txt
|   |   |   |   |       006.png
|   |   |   |   |       006.txt
|   |   |   |   |       007.png
|   |   |   |   |       007.txt
|   |   |   |   |       008.png
|   |   |   |   |       008.txt
|   |   |   |   |       009.png
|   |   |   |   |       009.txt
|   |   |   |   |       010.png
|   |   |   |   |       010.txt
|   |   |   |   |       011.png
|   |   |   |   |       011.txt
|   |   |   |   |       012.png
|   |   |   |   |       012.txt
|   |   |   |   |       013.png
|   |   |   |   |       013.txt
|   |   |   |   |       014.png
|   |   |   |   |       014.txt
|   |   |   |   |       015.png
|   |   |   |   |       015.txt
|   |   |   |   |       016.png
|   |   |   |   |       016.txt
|   |   |   |   |       017.png
|   |   |   |   |       017.txt
|   |   |   |   |       018.png
|   |   |   |   |       018.txt
|   |   |   |   |       019.png
|   |   |   |   |       019.txt
|   |   |   |   |       summary.json
|   |   |   |   |       
|   |   |   |   +---broken_small
|   |   |   |   |       000.png
|   |   |   |   |       000.txt
|   |   |   |   |       001.png
|   |   |   |   |       001.txt
|   |   |   |   |       002.png
|   |   |   |   |       002.txt
|   |   |   |   |       003.png
|   |   |   |   |       003.txt
|   |   |   |   |       004.png
|   |   |   |   |       004.txt
|   |   |   |   |       005.png
|   |   |   |   |       005.txt
|   |   |   |   |       006.png
|   |   |   |   |       006.txt
|   |   |   |   |       007.png
|   |   |   |   |       007.txt
|   |   |   |   |       008.png
|   |   |   |   |       008.txt
|   |   |   |   |       009.png
|   |   |   |   |       009.txt
|   |   |   |   |       010.png
|   |   |   |   |       010.txt
|   |   |   |   |       011.png
|   |   |   |   |       011.txt
|   |   |   |   |       012.png
|   |   |   |   |       012.txt
|   |   |   |   |       013.png
|   |   |   |   |       013.txt
|   |   |   |   |       014.png
|   |   |   |   |       014.txt
|   |   |   |   |       015.png
|   |   |   |   |       015.txt
|   |   |   |   |       016.png
|   |   |   |   |       016.txt
|   |   |   |   |       017.png
|   |   |   |   |       017.txt
|   |   |   |   |       018.png
|   |   |   |   |       018.txt
|   |   |   |   |       019.png
|   |   |   |   |       019.txt
|   |   |   |   |       020.png
|   |   |   |   |       020.txt
|   |   |   |   |       021.png
|   |   |   |   |       021.txt
|   |   |   |   |       summary.json
|   |   |   |   |       
|   |   |   |   +---contamination
|   |   |   |   |       000.png
|   |   |   |   |       000.txt
|   |   |   |   |       001.png
|   |   |   |   |       001.txt
|   |   |   |   |       002.png
|   |   |   |   |       002.txt
|   |   |   |   |       003.png
|   |   |   |   |       003.txt
|   |   |   |   |       004.png
|   |   |   |   |       004.txt
|   |   |   |   |       005.png
|   |   |   |   |       005.txt
|   |   |   |   |       006.png
|   |   |   |   |       006.txt
|   |   |   |   |       007.png
|   |   |   |   |       007.txt
|   |   |   |   |       008.png
|   |   |   |   |       008.txt
|   |   |   |   |       009.png
|   |   |   |   |       009.txt
|   |   |   |   |       010.png
|   |   |   |   |       010.txt
|   |   |   |   |       011.png
|   |   |   |   |       011.txt
|   |   |   |   |       012.png
|   |   |   |   |       012.txt
|   |   |   |   |       013.png
|   |   |   |   |       013.txt
|   |   |   |   |       014.png
|   |   |   |   |       014.txt
|   |   |   |   |       015.png
|   |   |   |   |       015.txt
|   |   |   |   |       016.png
|   |   |   |   |       016.txt
|   |   |   |   |       017.png
|   |   |   |   |       017.txt
|   |   |   |   |       018.png
|   |   |   |   |       018.txt
|   |   |   |   |       019.png
|   |   |   |   |       019.txt
|   |   |   |   |       020.png
|   |   |   |   |       020.txt
|   |   |   |   |       summary.json
|   |   |   |   |       
|   |   |   |   \---good
|   |   |   |           000.png
|   |   |   |           000.txt
|   |   |   |           001.png
|   |   |   |           001.txt
|   |   |   |           002.png
|   |   |   |           002.txt
|   |   |   |           003.png
|   |   |   |           003.txt
|   |   |   |           004.png
|   |   |   |           004.txt
|   |   |   |           005.png
|   |   |   |           005.txt
|   |   |   |           006.png
|   |   |   |           006.txt
|   |   |   |           007.png
|   |   |   |           007.txt
|   |   |   |           008.png
|   |   |   |           008.txt
|   |   |   |           009.png
|   |   |   |           009.txt
|   |   |   |           010.png
|   |   |   |           010.txt
|   |   |   |           011.png
|   |   |   |           011.txt
|   |   |   |           012.png
|   |   |   |           012.txt
|   |   |   |           013.png
|   |   |   |           013.txt
|   |   |   |           014.png
|   |   |   |           014.txt
|   |   |   |           015.png
|   |   |   |           015.txt
|   |   |   |           016.png
|   |   |   |           016.txt
|   |   |   |           017.png
|   |   |   |           017.txt
|   |   |   |           018.png
|   |   |   |           018.txt
|   |   |   |           019.png
|   |   |   |           019.txt
|   |   |   |           summary.json
|   |   |   |           
|   |   |   \---train
|   |   |       \---good
|   |   |               000.png
|   |   |               000.txt
|   |   |               001.png
|   |   |               001.txt
|   |   |               002.png
|   |   |               002.txt
|   |   |               003.png
|   |   |               003.txt
|   |   |               004.png
|   |   |               004.txt
|   |   |               005.png
|   |   |               005.txt
|   |   |               006.png
|   |   |               006.txt
|   |   |               007.png
|   |   |               007.txt
|   |   |               008.png
|   |   |               008.txt
|   |   |               009.png
|   |   |               009.txt
|   |   |               010.png
|   |   |               010.txt
|   |   |               011.png
|   |   |               011.txt
|   |   |               012.png
|   |   |               012.txt
|   |   |               013.png
|   |   |               013.txt
|   |   |               014.png
|   |   |               014.txt
|   |   |               015.png
|   |   |               015.txt
|   |   |               016.png
|   |   |               016.txt
|   |   |               017.png
|   |   |               017.txt
|   |   |               018.png
|   |   |               018.txt
|   |   |               019.png
|   |   |               019.txt
|   |   |               020.png
|   |   |               020.txt
|   |   |               021.png
|   |   |               021.txt
|   |   |               022.png
|   |   |               022.txt
|   |   |               023.png
|   |   |               023.txt
|   |   |               024.png
|   |   |               024.txt
|   |   |               025.png
|   |   |               025.txt
|   |   |               026.png
|   |   |               026.txt
|   |   |               027.png
|   |   |               027.txt
|   |   |               028.png
|   |   |               028.txt
|   |   |               029.png
|   |   |               029.txt
|   |   |               030.png
|   |   |               030.txt
|   |   |               031.png
|   |   |               031.txt
|   |   |               032.png
|   |   |               032.txt
|   |   |               033.png
|   |   |               033.txt
|   |   |               034.png
|   |   |               034.txt
|   |   |               035.png
|   |   |               035.txt
|   |   |               036.png
|   |   |               036.txt
|   |   |               037.png
|   |   |               037.txt
|   |   |               038.png
|   |   |               038.txt
|   |   |               039.png
|   |   |               039.txt
|   |   |               040.png
|   |   |               040.txt
|   |   |               041.png
|   |   |               041.txt
|   |   |               042.png
|   |   |               042.txt
|   |   |               043.png
|   |   |               043.txt
|   |   |               044.png
|   |   |               044.txt
|   |   |               045.png
|   |   |               045.txt
|   |   |               046.png
|   |   |               046.txt
|   |   |               047.png
|   |   |               047.txt
|   |   |               048.png
|   |   |               048.txt
|   |   |               049.png
|   |   |               049.txt
|   |   |               050.png
|   |   |               050.txt
|   |   |               051.png
|   |   |               051.txt
|   |   |               052.png
|   |   |               052.txt
|   |   |               053.png
|   |   |               053.txt
|   |   |               054.png
|   |   |               054.txt
|   |   |               055.png
|   |   |               055.txt
|   |   |               056.png
|   |   |               056.txt
|   |   |               057.png
|   |   |               057.txt
|   |   |               058.png
|   |   |               058.txt
|   |   |               059.png
|   |   |               059.txt
|   |   |               060.png
|   |   |               060.txt
|   |   |               061.png
|   |   |               061.txt
|   |   |               062.png
|   |   |               062.txt
|   |   |               063.png
|   |   |               063.txt
|   |   |               064.png
|   |   |               064.txt
|   |   |               065.png
|   |   |               065.txt
|   |   |               066.png
|   |   |               066.txt
|   |   |               067.png
|   |   |               067.txt
|   |   |               068.png
|   |   |               068.txt
|   |   |               069.png
|   |   |               069.txt
|   |   |               070.png
|   |   |               070.txt
|   |   |               071.png
|   |   |               071.txt
|   |   |               072.png
|   |   |               072.txt
|   |   |               073.png
|   |   |               073.txt
|   |   |               074.png
|   |   |               074.txt
|   |   |               075.png
|   |   |               075.txt
|   |   |               076.png
|   |   |               076.txt
|   |   |               077.png
|   |   |               077.txt
|   |   |               078.png
|   |   |               078.txt
|   |   |               079.png
|   |   |               079.txt
|   |   |               080.png
|   |   |               080.txt
|   |   |               081.png
|   |   |               081.txt
|   |   |               082.png
|   |   |               082.txt
|   |   |               083.png
|   |   |               083.txt
|   |   |               084.png
|   |   |               084.txt
|   |   |               085.png
|   |   |               085.txt
|   |   |               086.png
|   |   |               086.txt
|   |   |               087.png
|   |   |               087.txt
|   |   |               088.png
|   |   |               088.txt
|   |   |               089.png
|   |   |               089.txt
|   |   |               090.png
|   |   |               090.txt
|   |   |               091.png
|   |   |               091.txt
|   |   |               092.png
|   |   |               092.txt
|   |   |               093.png
|   |   |               093.txt
|   |   |               094.png
|   |   |               094.txt
|   |   |               095.png
|   |   |               095.txt
|   |   |               096.png
|   |   |               096.txt
|   |   |               097.png
|   |   |               097.txt
|   |   |               098.png
|   |   |               098.txt
|   |   |               099.png
|   |   |               099.txt
|   |   |               100.png
|   |   |               100.txt
|   |   |               101.png
|   |   |               101.txt
|   |   |               102.png
|   |   |               102.txt
|   |   |               103.png
|   |   |               103.txt
|   |   |               104.png
|   |   |               104.txt
|   |   |               105.png
|   |   |               105.txt
|   |   |               106.png
|   |   |               106.txt
|   |   |               107.png
|   |   |               107.txt
|   |   |               108.png
|   |   |               108.txt
|   |   |               109.png
|   |   |               109.txt
|   |   |               110.png
|   |   |               110.txt
|   |   |               111.png
|   |   |               111.txt
|   |   |               112.png
|   |   |               112.txt
|   |   |               113.png
|   |   |               113.txt
|   |   |               114.png
|   |   |               114.txt
|   |   |               115.png
|   |   |               115.txt
|   |   |               116.png
|   |   |               116.txt
|   |   |               117.png
|   |   |               117.txt
|   |   |               118.png
|   |   |               118.txt
|   |   |               119.png
|   |   |               119.txt
|   |   |               120.png
|   |   |               120.txt
|   |   |               121.png
|   |   |               121.txt
|   |   |               122.png
|   |   |               122.txt
|   |   |               123.png
|   |   |               123.txt
|   |   |               124.png
|   |   |               124.txt
|   |   |               125.png
|   |   |               125.txt
|   |   |               126.png
|   |   |               126.txt
|   |   |               127.png
|   |   |               127.txt
|   |   |               128.png
|   |   |               128.txt
|   |   |               129.png
|   |   |               129.txt
|   |   |               130.png
|   |   |               130.txt
|   |   |               131.png
|   |   |               131.txt
|   |   |               132.png
|   |   |               132.txt
|   |   |               133.png
|   |   |               133.txt
|   |   |               134.png
|   |   |               134.txt
|   |   |               135.png
|   |   |               135.txt
|   |   |               136.png
|   |   |               136.txt
|   |   |               137.png
|   |   |               137.txt
|   |   |               138.png
|   |   |               138.txt
|   |   |               139.png
|   |   |               139.txt
|   |   |               140.png
|   |   |               140.txt
|   |   |               141.png
|   |   |               141.txt
|   |   |               142.png
|   |   |               142.txt
|   |   |               143.png
|   |   |               143.txt
|   |   |               144.png
|   |   |               144.txt
|   |   |               145.png
|   |   |               145.txt
|   |   |               146.png
|   |   |               146.txt
|   |   |               147.png
|   |   |               147.txt
|   |   |               148.png
|   |   |               148.txt
|   |   |               149.png
|   |   |               149.txt
|   |   |               150.png
|   |   |               150.txt
|   |   |               151.png
|   |   |               151.txt
|   |   |               152.png
|   |   |               152.txt
|   |   |               153.png
|   |   |               153.txt
|   |   |               154.png
|   |   |               154.txt
|   |   |               155.png
|   |   |               155.txt
|   |   |               156.png
|   |   |               156.txt
|   |   |               157.png
|   |   |               157.txt
|   |   |               158.png
|   |   |               158.txt
|   |   |               159.png
|   |   |               159.txt
|   |   |               160.png
|   |   |               160.txt
|   |   |               161.png
|   |   |               161.txt
|   |   |               162.png
|   |   |               162.txt
|   |   |               163.png
|   |   |               163.txt
|   |   |               164.png
|   |   |               164.txt
|   |   |               165.png
|   |   |               165.txt
|   |   |               166.png
|   |   |               166.txt
|   |   |               167.png
|   |   |               167.txt
|   |   |               168.png
|   |   |               168.txt
|   |   |               169.png
|   |   |               169.txt
|   |   |               170.png
|   |   |               170.txt
|   |   |               171.png
|   |   |               171.txt
|   |   |               172.png
|   |   |               172.txt
|   |   |               173.png
|   |   |               173.txt
|   |   |               174.png
|   |   |               174.txt
|   |   |               175.png
|   |   |               175.txt
|   |   |               176.png
|   |   |               176.txt
|   |   |               177.png
|   |   |               177.txt
|   |   |               178.png
|   |   |               178.txt
|   |   |               179.png
|   |   |               179.txt
|   |   |               180.png
|   |   |               180.txt
|   |   |               181.png
|   |   |               181.txt
|   |   |               182.png
|   |   |               182.txt
|   |   |               183.png
|   |   |               183.txt
|   |   |               184.png
|   |   |               184.txt
|   |   |               185.png
|   |   |               185.txt
|   |   |               186.png
|   |   |               186.txt
|   |   |               187.png
|   |   |               187.txt
|   |   |               188.png
|   |   |               188.txt
|   |   |               189.png
|   |   |               189.txt
|   |   |               190.png
|   |   |               190.txt
|   |   |               191.png
|   |   |               191.txt
|   |   |               192.png
|   |   |               192.txt
|   |   |               193.png
|   |   |               193.txt
|   |   |               194.png
|   |   |               194.txt
|   |   |               195.png
|   |   |               195.txt
|   |   |               196.png
|   |   |               196.txt
|   |   |               197.png
|   |   |               197.txt
|   |   |               198.png
|   |   |               198.txt
|   |   |               199.png
|   |   |               199.txt
|   |   |               200.png
|   |   |               200.txt
|   |   |               201.png
|   |   |               201.txt
|   |   |               202.png
|   |   |               202.txt
|   |   |               203.png
|   |   |               203.txt
|   |   |               204.png
|   |   |               204.txt
|   |   |               205.png
|   |   |               205.txt
|   |   |               206.png
|   |   |               206.txt
|   |   |               207.png
|   |   |               207.txt
|   |   |               208.png
|   |   |               208.txt
|   |   |               summary.json
|   |   |               
|   |   +---cable
|   |   |   |   license.txt
|   |   |   |   normal_captions_index.json
|   |   |   |   readme.txt
|   |   |   |   
|   |   |   +---ground_truth
|   |   |   |   +---bent_wire
|   |   |   |   |       000_mask.png
|   |   |   |   |       001_mask.png
|   |   |   |   |       002_mask.png
|   |   |   |   |       003_mask.png
|   |   |   |   |       004_mask.png
|   |   |   |   |       005_mask.png
|   |   |   |   |       006_mask.png
|   |   |   |   |       007_mask.png
|   |   |   |   |       008_mask.png
|   |   |   |   |       009_mask.png
|   |   |   |   |       010_mask.png
|   |   |   |   |       011_mask.png
|   |   |   |   |       012_mask.png
|   |   |   |   |       
|   |   |   |   +---cable_swap
|   |   |   |   |       000_mask.png
|   |   |   |   |       001_mask.png
|   |   |   |   |       002_mask.png
|   |   |   |   |       003_mask.png
|   |   |   |   |       004_mask.png
|   |   |   |   |       005_mask.png
|   |   |   |   |       006_mask.png
|   |   |   |   |       007_mask.png
|   |   |   |   |       008_mask.png
|   |   |   |   |       009_mask.png
|   |   |   |   |       010_mask.png
|   |   |   |   |       011_mask.png
|   |   |   |   |       
|   |   |   |   +---combined
|   |   |   |   |       000_mask.png
|   |   |   |   |       001_mask.png
|   |   |   |   |       002_mask.png
|   |   |   |   |       003_mask.png
|   |   |   |   |       004_mask.png
|   |   |   |   |       005_mask.png
|   |   |   |   |       006_mask.png
|   |   |   |   |       007_mask.png
|   |   |   |   |       008_mask.png
|   |   |   |   |       009_mask.png
|   |   |   |   |       010_mask.png
|   |   |   |   |       
|   |   |   |   +---cut_inner_insulation
|   |   |   |   |       000_mask.png
|   |   |   |   |       001_mask.png
|   |   |   |   |       002_mask.png
|   |   |   |   |       003_mask.png
|   |   |   |   |       004_mask.png
|   |   |   |   |       005_mask.png
|   |   |   |   |       006_mask.png
|   |   |   |   |       007_mask.png
|   |   |   |   |       008_mask.png
|   |   |   |   |       009_mask.png
|   |   |   |   |       010_mask.png
|   |   |   |   |       011_mask.png
|   |   |   |   |       012_mask.png
|   |   |   |   |       013_mask.png
|   |   |   |   |       
|   |   |   |   +---cut_outer_insulation
|   |   |   |   |       000_mask.png
|   |   |   |   |       001_mask.png
|   |   |   |   |       002_mask.png
|   |   |   |   |       003_mask.png
|   |   |   |   |       004_mask.png
|   |   |   |   |       005_mask.png
|   |   |   |   |       006_mask.png
|   |   |   |   |       007_mask.png
|   |   |   |   |       008_mask.png
|   |   |   |   |       009_mask.png
|   |   |   |   |       
|   |   |   |   +---missing_cable
|   |   |   |   |       000_mask.png
|   |   |   |   |       001_mask.png
|   |   |   |   |       002_mask.png
|   |   |   |   |       003_mask.png
|   |   |   |   |       004_mask.png
|   |   |   |   |       005_mask.png
|   |   |   |   |       006_mask.png
|   |   |   |   |       007_mask.png
|   |   |   |   |       008_mask.png
|   |   |   |   |       009_mask.png
|   |   |   |   |       010_mask.png
|   |   |   |   |       011_mask.png
|   |   |   |   |       
|   |   |   |   +---missing_wire
|   |   |   |   |       000_mask.png
|   |   |   |   |       001_mask.png
|   |   |   |   |       002_mask.png
|   |   |   |   |       003_mask.png
|   |   |   |   |       004_mask.png
|   |   |   |   |       005_mask.png
|   |   |   |   |       006_mask.png
|   |   |   |   |       007_mask.png
|   |   |   |   |       008_mask.png
|   |   |   |   |       009_mask.png
|   |   |   |   |       
|   |   |   |   \---poke_insulation
|   |   |   |           000_mask.png
|   |   |   |           001_mask.png
|   |   |   |           002_mask.png
|   |   |   |           003_mask.png
|   |   |   |           004_mask.png
|   |   |   |           005_mask.png
|   |   |   |           006_mask.png
|   |   |   |           007_mask.png
|   |   |   |           008_mask.png
|   |   |   |           009_mask.png
|   |   |   |           
|   |   |   +---test
|   |   |   |   +---bent_wire
|   |   |   |   |       000.png
|   |   |   |   |       000.txt
|   |   |   |   |       001.png
|   |   |   |   |       001.txt
|   |   |   |   |       002.png
|   |   |   |   |       002.txt
|   |   |   |   |       003.png
|   |   |   |   |       003.txt
|   |   |   |   |       004.png
|   |   |   |   |       004.txt
|   |   |   |   |       005.png
|   |   |   |   |       005.txt
|   |   |   |   |       006.png
|   |   |   |   |       006.txt
|   |   |   |   |       007.png
|   |   |   |   |       007.txt
|   |   |   |   |       008.png
|   |   |   |   |       008.txt
|   |   |   |   |       009.png
|   |   |   |   |       009.txt
|   |   |   |   |       010.png
|   |   |   |   |       010.txt
|   |   |   |   |       011.png
|   |   |   |   |       011.txt
|   |   |   |   |       012.png
|   |   |   |   |       012.txt
|   |   |   |   |       summary.json
|   |   |   |   |       
|   |   |   |   +---cable_swap
|   |   |   |   |       000.png
|   |   |   |   |       000.txt
|   |   |   |   |       001.png
|   |   |   |   |       001.txt
|   |   |   |   |       002.png
|   |   |   |   |       002.txt
|   |   |   |   |       003.png
|   |   |   |   |       003.txt
|   |   |   |   |       004.png
|   |   |   |   |       004.txt
|   |   |   |   |       005.png
|   |   |   |   |       005.txt
|   |   |   |   |       006.png
|   |   |   |   |       006.txt
|   |   |   |   |       007.png
|   |   |   |   |       007.txt
|   |   |   |   |       008.png
|   |   |   |   |       008.txt
|   |   |   |   |       009.png
|   |   |   |   |       009.txt
|   |   |   |   |       010.png
|   |   |   |   |       010.txt
|   |   |   |   |       011.png
|   |   |   |   |       011.txt
|   |   |   |   |       summary.json
|   |   |   |   |       
|   |   |   |   +---combined
|   |   |   |   |       000.png
|   |   |   |   |       000.txt
|   |   |   |   |       001.png
|   |   |   |   |       001.txt
|   |   |   |   |       002.png
|   |   |   |   |       002.txt
|   |   |   |   |       003.png
|   |   |   |   |       003.txt
|   |   |   |   |       004.png
|   |   |   |   |       004.txt
|   |   |   |   |       005.png
|   |   |   |   |       005.txt
|   |   |   |   |       006.png
|   |   |   |   |       006.txt
|   |   |   |   |       007.png
|   |   |   |   |       007.txt
|   |   |   |   |       008.png
|   |   |   |   |       008.txt
|   |   |   |   |       009.png
|   |   |   |   |       009.txt
|   |   |   |   |       010.png
|   |   |   |   |       010.txt
|   |   |   |   |       summary.json
|   |   |   |   |       
|   |   |   |   +---cut_inner_insulation
|   |   |   |   |       000.png
|   |   |   |   |       000.txt
|   |   |   |   |       001.png
|   |   |   |   |       001.txt
|   |   |   |   |       002.png
|   |   |   |   |       002.txt
|   |   |   |   |       003.png
|   |   |   |   |       003.txt
|   |   |   |   |       004.png
|   |   |   |   |       004.txt
|   |   |   |   |       005.png
|   |   |   |   |       005.txt
|   |   |   |   |       006.png
|   |   |   |   |       006.txt
|   |   |   |   |       007.png
|   |   |   |   |       007.txt
|   |   |   |   |       008.png
|   |   |   |   |       008.txt
|   |   |   |   |       009.png
|   |   |   |   |       009.txt
|   |   |   |   |       010.png
|   |   |   |   |       010.txt
|   |   |   |   |       011.png
|   |   |   |   |       011.txt
|   |   |   |   |       012.png
|   |   |   |   |       012.txt
|   |   |   |   |       013.png
|   |   |   |   |       013.txt
|   |   |   |   |       summary.json
|   |   |   |   |       
|   |   |   |   +---cut_outer_insulation
|   |   |   |   |       000.png
|   |   |   |   |       000.txt
|   |   |   |   |       001.png
|   |   |   |   |       001.txt
|   |   |   |   |       002.png
|   |   |   |   |       002.txt
|   |   |   |   |       003.png
|   |   |   |   |       003.txt
|   |   |   |   |       004.png
|   |   |   |   |       004.txt
|   |   |   |   |       005.png
|   |   |   |   |       005.txt
|   |   |   |   |       006.png
|   |   |   |   |       006.txt
|   |   |   |   |       007.png
|   |   |   |   |       007.txt
|   |   |   |   |       008.png
|   |   |   |   |       008.txt
|   |   |   |   |       009.png
|   |   |   |   |       009.txt
|   |   |   |   |       summary.json
|   |   |   |   |       
|   |   |   |   +---good
|   |   |   |   |       000.png
|   |   |   |   |       000.txt
|   |   |   |   |       001.png
|   |   |   |   |       001.txt
|   |   |   |   |       002.png
|   |   |   |   |       002.txt
|   |   |   |   |       003.png
|   |   |   |   |       003.txt
|   |   |   |   |       004.png
|   |   |   |   |       004.txt
|   |   |   |   |       005.png
|   |   |   |   |       005.txt
|   |   |   |   |       006.png
|   |   |   |   |       006.txt
|   |   |   |   |       007.png
|   |   |   |   |       007.txt
|   |   |   |   |       008.png
|   |   |   |   |       008.txt
|   |   |   |   |       009.png
|   |   |   |   |       009.txt
|   |   |   |   |       010.png
|   |   |   |   |       010.txt
|   |   |   |   |       011.png
|   |   |   |   |       011.txt
|   |   |   |   |       012.png
|   |   |   |   |       012.txt
|   |   |   |   |       013.png
|   |   |   |   |       013.txt
|   |   |   |   |       014.png
|   |   |   |   |       014.txt
|   |   |   |   |       015.png
|   |   |   |   |       015.txt
|   |   |   |   |       016.png
|   |   |   |   |       016.txt
|   |   |   |   |       017.png
|   |   |   |   |       017.txt
|   |   |   |   |       018.png
|   |   |   |   |       018.txt
|   |   |   |   |       019.png
|   |   |   |   |       019.txt
|   |   |   |   |       020.png
|   |   |   |   |       020.txt
|   |   |   |   |       021.png
|   |   |   |   |       021.txt
|   |   |   |   |       022.png
|   |   |   |   |       022.txt
|   |   |   |   |       023.png
|   |   |   |   |       023.txt
|   |   |   |   |       024.png
|   |   |   |   |       024.txt
|   |   |   |   |       025.png
|   |   |   |   |       025.txt
|   |   |   |   |       026.png
|   |   |   |   |       026.txt
|   |   |   |   |       027.png
|   |   |   |   |       027.txt
|   |   |   |   |       028.png
|   |   |   |   |       028.txt
|   |   |   |   |       029.png
|   |   |   |   |       029.txt
|   |   |   |   |       030.png
|   |   |   |   |       030.txt
|   |   |   |   |       031.png
|   |   |   |   |       031.txt
|   |   |   |   |       032.png
|   |   |   |   |       032.txt
|   |   |   |   |       033.png
|   |   |   |   |       033.txt
|   |   |   |   |       034.png
|   |   |   |   |       034.txt
|   |   |   |   |       035.png
|   |   |   |   |       035.txt
|   |   |   |   |       036.png
|   |   |   |   |       036.txt
|   |   |   |   |       037.png
|   |   |   |   |       037.txt
|   |   |   |   |       038.png
|   |   |   |   |       038.txt
|   |   |   |   |       039.png
|   |   |   |   |       039.txt
|   |   |   |   |       040.png
|   |   |   |   |       040.txt
|   |   |   |   |       041.png
|   |   |   |   |       041.txt
|   |   |   |   |       042.png
|   |   |   |   |       042.txt
|   |   |   |   |       043.png
|   |   |   |   |       043.txt
|   |   |   |   |       044.png
|   |   |   |   |       044.txt
|   |   |   |   |       045.png
|   |   |   |   |       045.txt
|   |   |   |   |       046.png
|   |   |   |   |       046.txt
|   |   |   |   |       047.png
|   |   |   |   |       047.txt
|   |   |   |   |       048.png
|   |   |   |   |       048.txt
|   |   |   |   |       049.png
|   |   |   |   |       049.txt
|   |   |   |   |       050.png
|   |   |   |   |       050.txt
|   |   |   |   |       051.png
|   |   |   |   |       051.txt
|   |   |   |   |       052.png
|   |   |   |   |       052.txt
|   |   |   |   |       053.png
|   |   |   |   |       053.txt
|   |   |   |   |       054.png
|   |   |   |   |       054.txt
|   |   |   |   |       055.png
|   |   |   |   |       055.txt
|   |   |   |   |       056.png
|   |   |   |   |       056.txt
|   |   |   |   |       057.png
|   |   |   |   |       057.txt
|   |   |   |   |       summary.json
|   |   |   |   |       
|   |   |   |   +---missing_cable
|   |   |   |   |       000.png
|   |   |   |   |       000.txt
|   |   |   |   |       001.png
|   |   |   |   |       001.txt
|   |   |   |   |       002.png
|   |   |   |   |       002.txt
|   |   |   |   |       003.png
|   |   |   |   |       003.txt
|   |   |   |   |       004.png
|   |   |   |   |       004.txt
|   |   |   |   |       005.png
|   |   |   |   |       005.txt
|   |   |   |   |       006.png
|   |   |   |   |       006.txt
|   |   |   |   |       007.png
|   |   |   |   |       007.txt
|   |   |   |   |       008.png
|   |   |   |   |       008.txt
|   |   |   |   |       009.png
|   |   |   |   |       009.txt
|   |   |   |   |       010.png
|   |   |   |   |       010.txt
|   |   |   |   |       011.png
|   |   |   |   |       011.txt
|   |   |   |   |       summary.json
|   |   |   |   |       
|   |   |   |   +---missing_wire
|   |   |   |   |       000.png
|   |   |   |   |       000.txt
|   |   |   |   |       001.png
|   |   |   |   |       001.txt
|   |   |   |   |       002.png
|   |   |   |   |       002.txt
|   |   |   |   |       003.png
|   |   |   |   |       003.txt
|   |   |   |   |       004.png
|   |   |   |   |       004.txt
|   |   |   |   |       005.png
|   |   |   |   |       005.txt
|   |   |   |   |       006.png
|   |   |   |   |       006.txt
|   |   |   |   |       007.png
|   |   |   |   |       007.txt
|   |   |   |   |       008.png
|   |   |   |   |       008.txt
|   |   |   |   |       009.png
|   |   |   |   |       009.txt
|   |   |   |   |       summary.json
|   |   |   |   |       
|   |   |   |   \---poke_insulation
|   |   |   |           000.png
|   |   |   |           000.txt
|   |   |   |           001.png
|   |   |   |           001.txt
|   |   |   |           002.png
|   |   |   |           002.txt
|   |   |   |           003.png
|   |   |   |           003.txt
|   |   |   |           004.png
|   |   |   |           004.txt
|   |   |   |           005.png
|   |   |   |           005.txt
|   |   |   |           006.png
|   |   |   |           006.txt
|   |   |   |           007.png
|   |   |   |           007.txt
|   |   |   |           008.png
|   |   |   |           008.txt
|   |   |   |           009.png
|   |   |   |           009.txt
|   |   |   |           summary.json
|   |   |   |           
|   |   |   \---train
|   |   |       \---good
|   |   |               000.png
|   |   |               000.txt
|   |   |               001.png
|   |   |               001.txt
|   |   |               002.png
|   |   |               002.txt
|   |   |               003.png
|   |   |               003.txt
|   |   |               004.png
|   |   |               004.txt
|   |   |               005.png
|   |   |               005.txt
|   |   |               006.png
|   |   |               006.txt
|   |   |               007.png
|   |   |               007.txt
|   |   |               008.png
|   |   |               008.txt
|   |   |               009.png
|   |   |               009.txt
|   |   |               010.png
|   |   |               010.txt
|   |   |               011.png
|   |   |               011.txt
|   |   |               012.png
|   |   |               012.txt
|   |   |               013.png
|   |   |               013.txt
|   |   |               014.png
|   |   |               014.txt
|   |   |               015.png
|   |   |               015.txt
|   |   |               016.png
|   |   |               016.txt
|   |   |               017.png
|   |   |               017.txt
|   |   |               018.png
|   |   |               018.txt
|   |   |               019.png
|   |   |               019.txt
|   |   |               020.png
|   |   |               020.txt
|   |   |               021.png
|   |   |               021.txt
|   |   |               022.png
|   |   |               022.txt
|   |   |               023.png
|   |   |               023.txt
|   |   |               024.png
|   |   |               024.txt
|   |   |               025.png
|   |   |               025.txt
|   |   |               026.png
|   |   |               026.txt
|   |   |               027.png
|   |   |               027.txt
|   |   |               028.png
|   |   |               028.txt
|   |   |               029.png
|   |   |               029.txt
|   |   |               030.png
|   |   |               030.txt
|   |   |               031.png
|   |   |               031.txt
|   |   |               032.png
|   |   |               032.txt
|   |   |               033.png
|   |   |               033.txt
|   |   |               034.png
|   |   |               034.txt
|   |   |               035.png
|   |   |               035.txt
|   |   |               036.png
|   |   |               036.txt
|   |   |               037.png
|   |   |               037.txt
|   |   |               038.png
|   |   |               038.txt
|   |   |               039.png
|   |   |               039.txt
|   |   |               040.png
|   |   |               040.txt
|   |   |               041.png
|   |   |               041.txt
|   |   |               042.png
|   |   |               042.txt
|   |   |               043.png
|   |   |               043.txt
|   |   |               044.png
|   |   |               044.txt
|   |   |               045.png
|   |   |               045.txt
|   |   |               046.png
|   |   |               046.txt
|   |   |               047.png
|   |   |               047.txt
|   |   |               048.png
|   |   |               048.txt
|   |   |               049.png
|   |   |               049.txt
|   |   |               050.png
|   |   |               050.txt
|   |   |               051.png
|   |   |               051.txt
|   |   |               052.png
|   |   |               052.txt
|   |   |               053.png
|   |   |               053.txt
|   |   |               054.png
|   |   |               054.txt
|   |   |               055.png
|   |   |               055.txt
|   |   |               056.png
|   |   |               056.txt
|   |   |               057.png
|   |   |               057.txt
|   |   |               058.png
|   |   |               058.txt
|   |   |               059.png
|   |   |               059.txt
|   |   |               060.png
|   |   |               060.txt
|   |   |               061.png
|   |   |               061.txt
|   |   |               062.png
|   |   |               062.txt
|   |   |               063.png
|   |   |               063.txt
|   |   |               064.png
|   |   |               064.txt
|   |   |               065.png
|   |   |               065.txt
|   |   |               066.png
|   |   |               066.txt
|   |   |               067.png
|   |   |               067.txt
|   |   |               068.png
|   |   |               068.txt
|   |   |               069.png
|   |   |               069.txt
|   |   |               070.png
|   |   |               070.txt
|   |   |               071.png
|   |   |               071.txt
|   |   |               072.png
|   |   |               072.txt
|   |   |               073.png
|   |   |               073.txt
|   |   |               074.png
|   |   |               074.txt
|   |   |               075.png
|   |   |               075.txt
|   |   |               076.png
|   |   |               076.txt
|   |   |               077.png
|   |   |               077.txt
|   |   |               078.png
|   |   |               078.txt
|   |   |               079.png
|   |   |               079.txt
|   |   |               080.png
|   |   |               080.txt
|   |   |               081.png
|   |   |               081.txt
|   |   |               082.png
|   |   |               082.txt
|   |   |               083.png
|   |   |               083.txt
|   |   |               084.png
|   |   |               084.txt
|   |   |               085.png
|   |   |               085.txt
|   |   |               086.png
|   |   |               086.txt
|   |   |               087.png
|   |   |               087.txt
|   |   |               088.png
|   |   |               088.txt
|   |   |               089.png
|   |   |               089.txt
|   |   |               090.png
|   |   |               090.txt
|   |   |               091.png
|   |   |               091.txt
|   |   |               092.png
|   |   |               092.txt
|   |   |               093.png
|   |   |               093.txt
|   |   |               094.png
|   |   |               094.txt
|   |   |               095.png
|   |   |               095.txt
|   |   |               096.png
|   |   |               096.txt
|   |   |               097.png
|   |   |               097.txt
|   |   |               098.png
|   |   |               098.txt
|   |   |               099.png
|   |   |               099.txt
|   |   |               100.png
|   |   |               100.txt
|   |   |               101.png
|   |   |               101.txt
|   |   |               102.png
|   |   |               102.txt
|   |   |               103.png
|   |   |               103.txt
|   |   |               104.png
|   |   |               104.txt
|   |   |               105.png
|   |   |               105.txt
|   |   |               106.png
|   |   |               106.txt
|   |   |               107.png
|   |   |               107.txt
|   |   |               108.png
|   |   |               108.txt
|   |   |               109.png
|   |   |               109.txt
|   |   |               110.png
|   |   |               110.txt
|   |   |               111.png
|   |   |               111.txt
|   |   |               112.png
|   |   |               112.txt
|   |   |               113.png
|   |   |               113.txt
|   |   |               114.png
|   |   |               114.txt
|   |   |               115.png
|   |   |               115.txt
|   |   |               116.png
|   |   |               116.txt
|   |   |               117.png
|   |   |               117.txt
|   |   |               118.png
|   |   |               118.txt
|   |   |               119.png
|   |   |               119.txt
|   |   |               120.png
|   |   |               120.txt
|   |   |               121.png
|   |   |               121.txt
|   |   |               122.png
|   |   |               122.txt
|   |   |               123.png
|   |   |               123.txt
|   |   |               124.png
|   |   |               124.txt
|   |   |               125.png
|   |   |               125.txt
|   |   |               126.png
|   |   |               126.txt
|   |   |               127.png
|   |   |               127.txt
|   |   |               128.png
|   |   |               128.txt
|   |   |               129.png
|   |   |               129.txt
|   |   |               130.png
|   |   |               130.txt
|   |   |               131.png
|   |   |               131.txt
|   |   |               132.png
|   |   |               132.txt
|   |   |               133.png
|   |   |               133.txt
|   |   |               134.png
|   |   |               134.txt
|   |   |               135.png
|   |   |               135.txt
|   |   |               136.png
|   |   |               136.txt
|   |   |               137.png
|   |   |               137.txt
|   |   |               138.png
|   |   |               138.txt
|   |   |               139.png
|   |   |               139.txt
|   |   |               140.png
|   |   |               140.txt
|   |   |               141.png
|   |   |               141.txt
|   |   |               142.png
|   |   |               142.txt
|   |   |               143.png
|   |   |               143.txt
|   |   |               144.png
|   |   |               144.txt
|   |   |               145.png
|   |   |               145.txt
|   |   |               146.png
|   |   |               146.txt
|   |   |               147.png
|   |   |               147.txt
|   |   |               148.png
|   |   |               148.txt
|   |   |               149.png
|   |   |               149.txt
|   |   |               150.png
|   |   |               150.txt
|   |   |               151.png
|   |   |               151.txt
|   |   |               152.png
|   |   |               152.txt
|   |   |               153.png
|   |   |               153.txt
|   |   |               154.png
|   |   |               154.txt
|   |   |               155.png
|   |   |               155.txt
|   |   |               156.png
|   |   |               156.txt
|   |   |               157.png
|   |   |               157.txt
|   |   |               158.png
|   |   |               158.txt
|   |   |               159.png
|   |   |               159.txt
|   |   |               160.png
|   |   |               160.txt
|   |   |               161.png
|   |   |               161.txt
|   |   |               162.png
|   |   |               162.txt
|   |   |               163.png
|   |   |               163.txt
|   |   |               164.png
|   |   |               164.txt
|   |   |               165.png
|   |   |               165.txt
|   |   |               166.png
|   |   |               166.txt
|   |   |               167.png
|   |   |               167.txt
|   |   |               168.png
|   |   |               168.txt
|   |   |               169.png
|   |   |               169.txt
|   |   |               170.png
|   |   |               170.txt
|   |   |               171.png
|   |   |               171.txt
|   |   |               172.png
|   |   |               172.txt
|   |   |               173.png
|   |   |               173.txt
|   |   |               174.png
|   |   |               174.txt
|   |   |               175.png
|   |   |               175.txt
|   |   |               176.png
|   |   |               176.txt
|   |   |               177.png
|   |   |               177.txt
|   |   |               178.png
|   |   |               178.txt
|   |   |               179.png
|   |   |               179.txt
|   |   |               180.png
|   |   |               180.txt
|   |   |               181.png
|   |   |               181.txt
|   |   |               182.png
|   |   |               182.txt
|   |   |               183.png
|   |   |               183.txt
|   |   |               184.png
|   |   |               184.txt
|   |   |               185.png
|   |   |               185.txt
|   |   |               186.png
|   |   |               186.txt
|   |   |               187.png
|   |   |               187.txt
|   |   |               188.png
|   |   |               188.txt
|   |   |               189.png
|   |   |               189.txt
|   |   |               190.png
|   |   |               190.txt
|   |   |               191.png
|   |   |               191.txt
|   |   |               192.png
|   |   |               192.txt
|   |   |               193.png
|   |   |               193.txt
|   |   |               194.png
|   |   |               194.txt
|   |   |               195.png
|   |   |               195.txt
|   |   |               196.png
|   |   |               196.txt
|   |   |               197.png
|   |   |               197.txt
|   |   |               198.png
|   |   |               198.txt
|   |   |               199.png
|   |   |               199.txt
|   |   |               200.png
|   |   |               200.txt
|   |   |               201.png
|   |   |               201.txt
|   |   |               202.png
|   |   |               202.txt
|   |   |               203.png
|   |   |               203.txt
|   |   |               204.png
|   |   |               204.txt
|   |   |               205.png
|   |   |               205.txt
|   |   |               206.png
|   |   |               206.txt
|   |   |               207.png
|   |   |               207.txt
|   |   |               208.png
|   |   |               208.txt
|   |   |               209.png
|   |   |               209.txt
|   |   |               210.png
|   |   |               210.txt
|   |   |               211.png
|   |   |               211.txt
|   |   |               212.png
|   |   |               212.txt
|   |   |               213.png
|   |   |               213.txt
|   |   |               214.png
|   |   |               214.txt
|   |   |               215.png
|   |   |               215.txt
|   |   |               216.png
|   |   |               216.txt
|   |   |               217.png
|   |   |               217.txt
|   |   |               218.png
|   |   |               218.txt
|   |   |               219.png
|   |   |               219.txt
|   |   |               220.png
|   |   |               220.txt
|   |   |               221.png
|   |   |               221.txt
|   |   |               222.png
|   |   |               222.txt
|   |   |               223.png
|   |   |               223.txt
|   |   |               summary.json
|   |   |               
|   |   +---capsule
|   |   |   |   license.txt
|   |   |   |   normal_captions_index.json
|   |   |   |   readme.txt
|   |   |   |   
|   |   |   +---ground_truth
|   |   |   |   +---crack
|   |   |   |   |       000_mask.png
|   |   |   |   |       001_mask.png
|   |   |   |   |       002_mask.png
|   |   |   |   |       003_mask.png
|   |   |   |   |       004_mask.png
|   |   |   |   |       005_mask.png
|   |   |   |   |       006_mask.png
|   |   |   |   |       007_mask.png
|   |   |   |   |       008_mask.png
|   |   |   |   |       009_mask.png
|   |   |   |   |       010_mask.png
|   |   |   |   |       011_mask.png
|   |   |   |   |       012_mask.png
|   |   |   |   |       013_mask.png
|   |   |   |   |       014_mask.png
|   |   |   |   |       015_mask.png
|   |   |   |   |       016_mask.png
|   |   |   |   |       017_mask.png
|   |   |   |   |       018_mask.png
|   |   |   |   |       019_mask.png
|   |   |   |   |       020_mask.png
|   |   |   |   |       021_mask.png
|   |   |   |   |       022_mask.png
|   |   |   |   |       
|   |   |   |   +---faulty_imprint
|   |   |   |   |       000_mask.png
|   |   |   |   |       001_mask.png
|   |   |   |   |       002_mask.png
|   |   |   |   |       003_mask.png
|   |   |   |   |       004_mask.png
|   |   |   |   |       005_mask.png
|   |   |   |   |       006_mask.png
|   |   |   |   |       007_mask.png
|   |   |   |   |       008_mask.png
|   |   |   |   |       009_mask.png
|   |   |   |   |       010_mask.png
|   |   |   |   |       011_mask.png
|   |   |   |   |       012_mask.png
|   |   |   |   |       013_mask.png
|   |   |   |   |       014_mask.png
|   |   |   |   |       015_mask.png
|   |   |   |   |       016_mask.png
|   |   |   |   |       017_mask.png
|   |   |   |   |       018_mask.png
|   |   |   |   |       019_mask.png
|   |   |   |   |       020_mask.png
|   |   |   |   |       021_mask.png
|   |   |   |   |       
|   |   |   |   +---poke
|   |   |   |   |       000_mask.png
|   |   |   |   |       001_mask.png
|   |   |   |   |       002_mask.png
|   |   |   |   |       003_mask.png
|   |   |   |   |       004_mask.png
|   |   |   |   |       005_mask.png
|   |   |   |   |       006_mask.png
|   |   |   |   |       007_mask.png
|   |   |   |   |       008_mask.png
|   |   |   |   |       009_mask.png
|   |   |   |   |       010_mask.png
|   |   |   |   |       011_mask.png
|   |   |   |   |       012_mask.png
|   |   |   |   |       013_mask.png
|   |   |   |   |       014_mask.png
|   |   |   |   |       015_mask.png
|   |   |   |   |       016_mask.png
|   |   |   |   |       017_mask.png
|   |   |   |   |       018_mask.png
|   |   |   |   |       019_mask.png
|   |   |   |   |       020_mask.png
|   |   |   |   |       
|   |   |   |   +---scratch
|   |   |   |   |       000_mask.png
|   |   |   |   |       001_mask.png
|   |   |   |   |       002_mask.png
|   |   |   |   |       003_mask.png
|   |   |   |   |       004_mask.png
|   |   |   |   |       005_mask.png
|   |   |   |   |       006_mask.png
|   |   |   |   |       007_mask.png
|   |   |   |   |       008_mask.png
|   |   |   |   |       009_mask.png
|   |   |   |   |       010_mask.png
|   |   |   |   |       011_mask.png
|   |   |   |   |       012_mask.png
|   |   |   |   |       013_mask.png
|   |   |   |   |       014_mask.png
|   |   |   |   |       015_mask.png
|   |   |   |   |       016_mask.png
|   |   |   |   |       017_mask.png
|   |   |   |   |       018_mask.png
|   |   |   |   |       019_mask.png
|   |   |   |   |       020_mask.png
|   |   |   |   |       021_mask.png
|   |   |   |   |       022_mask.png
|   |   |   |   |       
|   |   |   |   \---squeeze
|   |   |   |           000_mask.png
|   |   |   |           001_mask.png
|   |   |   |           002_mask.png
|   |   |   |           003_mask.png
|   |   |   |           004_mask.png
|   |   |   |           005_mask.png
|   |   |   |           006_mask.png
|   |   |   |           007_mask.png
|   |   |   |           008_mask.png
|   |   |   |           009_mask.png
|   |   |   |           010_mask.png
|   |   |   |           011_mask.png
|   |   |   |           012_mask.png
|   |   |   |           013_mask.png
|   |   |   |           014_mask.png
|   |   |   |           015_mask.png
|   |   |   |           016_mask.png
|   |   |   |           017_mask.png
|   |   |   |           018_mask.png
|   |   |   |           019_mask.png
|   |   |   |           
|   |   |   +---test
|   |   |   |   +---crack
|   |   |   |   |       000.png
|   |   |   |   |       000.txt
|   |   |   |   |       001.png
|   |   |   |   |       001.txt
|   |   |   |   |       002.png
|   |   |   |   |       002.txt
|   |   |   |   |       003.png
|   |   |   |   |       003.txt
|   |   |   |   |       004.png
|   |   |   |   |       004.txt
|   |   |   |   |       005.png
|   |   |   |   |       005.txt
|   |   |   |   |       006.png
|   |   |   |   |       006.txt
|   |   |   |   |       007.png
|   |   |   |   |       007.txt
|   |   |   |   |       008.png
|   |   |   |   |       008.txt
|   |   |   |   |       009.png
|   |   |   |   |       009.txt
|   |   |   |   |       010.png
|   |   |   |   |       010.txt
|   |   |   |   |       011.png
|   |   |   |   |       011.txt
|   |   |   |   |       012.png
|   |   |   |   |       012.txt
|   |   |   |   |       013.png
|   |   |   |   |       013.txt
|   |   |   |   |       014.png
|   |   |   |   |       014.txt
|   |   |   |   |       015.png
|   |   |   |   |       015.txt
|   |   |   |   |       016.png
|   |   |   |   |       016.txt
|   |   |   |   |       017.png
|   |   |   |   |       017.txt
|   |   |   |   |       018.png
|   |   |   |   |       018.txt
|   |   |   |   |       019.png
|   |   |   |   |       019.txt
|   |   |   |   |       020.png
|   |   |   |   |       020.txt
|   |   |   |   |       021.png
|   |   |   |   |       021.txt
|   |   |   |   |       022.png
|   |   |   |   |       022.txt
|   |   |   |   |       summary.json
|   |   |   |   |       
|   |   |   |   +---faulty_imprint
|   |   |   |   |       000.png
|   |   |   |   |       000.txt
|   |   |   |   |       001.png
|   |   |   |   |       001.txt
|   |   |   |   |       002.png
|   |   |   |   |       002.txt
|   |   |   |   |       003.png
|   |   |   |   |       003.txt
|   |   |   |   |       004.png
|   |   |   |   |       004.txt
|   |   |   |   |       005.png
|   |   |   |   |       005.txt
|   |   |   |   |       006.png
|   |   |   |   |       006.txt
|   |   |   |   |       007.png
|   |   |   |   |       007.txt
|   |   |   |   |       008.png
|   |   |   |   |       008.txt
|   |   |   |   |       009.png
|   |   |   |   |       009.txt
|   |   |   |   |       010.png
|   |   |   |   |       010.txt
|   |   |   |   |       011.png
|   |   |   |   |       011.txt
|   |   |   |   |       012.png
|   |   |   |   |       012.txt
|   |   |   |   |       013.png
|   |   |   |   |       013.txt
|   |   |   |   |       014.png
|   |   |   |   |       014.txt
|   |   |   |   |       015.png
|   |   |   |   |       015.txt
|   |   |   |   |       016.png
|   |   |   |   |       016.txt
|   |   |   |   |       017.png
|   |   |   |   |       017.txt
|   |   |   |   |       018.png
|   |   |   |   |       018.txt
|   |   |   |   |       019.png
|   |   |   |   |       019.txt
|   |   |   |   |       020.png
|   |   |   |   |       020.txt
|   |   |   |   |       021.png
|   |   |   |   |       021.txt
|   |   |   |   |       summary.json
|   |   |   |   |       
|   |   |   |   +---good
|   |   |   |   |       000.png
|   |   |   |   |       000.txt
|   |   |   |   |       001.png
|   |   |   |   |       001.txt
|   |   |   |   |       002.png
|   |   |   |   |       002.txt
|   |   |   |   |       003.png
|   |   |   |   |       003.txt
|   |   |   |   |       004.png
|   |   |   |   |       004.txt
|   |   |   |   |       005.png
|   |   |   |   |       005.txt
|   |   |   |   |       006.png
|   |   |   |   |       006.txt
|   |   |   |   |       007.png
|   |   |   |   |       007.txt
|   |   |   |   |       008.png
|   |   |   |   |       008.txt
|   |   |   |   |       009.png
|   |   |   |   |       009.txt
|   |   |   |   |       010.png
|   |   |   |   |       010.txt
|   |   |   |   |       011.png
|   |   |   |   |       011.txt
|   |   |   |   |       012.png
|   |   |   |   |       012.txt
|   |   |   |   |       013.png
|   |   |   |   |       013.txt
|   |   |   |   |       014.png
|   |   |   |   |       014.txt
|   |   |   |   |       015.png
|   |   |   |   |       015.txt
|   |   |   |   |       016.png
|   |   |   |   |       016.txt
|   |   |   |   |       017.png
|   |   |   |   |       017.txt
|   |   |   |   |       018.png
|   |   |   |   |       018.txt
|   |   |   |   |       019.png
|   |   |   |   |       019.txt
|   |   |   |   |       020.png
|   |   |   |   |       020.txt
|   |   |   |   |       021.png
|   |   |   |   |       021.txt
|   |   |   |   |       022.png
|   |   |   |   |       022.txt
|   |   |   |   |       summary.json
|   |   |   |   |       
|   |   |   |   +---poke
|   |   |   |   |       000.png
|   |   |   |   |       000.txt
|   |   |   |   |       001.png
|   |   |   |   |       001.txt
|   |   |   |   |       002.png
|   |   |   |   |       002.txt
|   |   |   |   |       003.png
|   |   |   |   |       003.txt
|   |   |   |   |       004.png
|   |   |   |   |       004.txt
|   |   |   |   |       005.png
|   |   |   |   |       005.txt
|   |   |   |   |       006.png
|   |   |   |   |       006.txt
|   |   |   |   |       007.png
|   |   |   |   |       007.txt
|   |   |   |   |       008.png
|   |   |   |   |       008.txt
|   |   |   |   |       009.png
|   |   |   |   |       009.txt
|   |   |   |   |       010.png
|   |   |   |   |       010.txt
|   |   |   |   |       011.png
|   |   |   |   |       011.txt
|   |   |   |   |       012.png
|   |   |   |   |       012.txt
|   |   |   |   |       013.png
|   |   |   |   |       013.txt
|   |   |   |   |       014.png
|   |   |   |   |       014.txt
|   |   |   |   |       015.png
|   |   |   |   |       015.txt
|   |   |   |   |       016.png
|   |   |   |   |       016.txt
|   |   |   |   |       017.png
|   |   |   |   |       017.txt
|   |   |   |   |       018.png
|   |   |   |   |       018.txt
|   |   |   |   |       019.png
|   |   |   |   |       019.txt
|   |   |   |   |       020.png
|   |   |   |   |       020.txt
|   |   |   |   |       summary.json
|   |   |   |   |       
|   |   |   |   +---scratch
|   |   |   |   |       000.png
|   |   |   |   |       000.txt
|   |   |   |   |       001.png
|   |   |   |   |       001.txt
|   |   |   |   |       002.png
|   |   |   |   |       002.txt
|   |   |   |   |       003.png
|   |   |   |   |       003.txt
|   |   |   |   |       004.png
|   |   |   |   |       004.txt
|   |   |   |   |       005.png
|   |   |   |   |       005.txt
|   |   |   |   |       006.png
|   |   |   |   |       006.txt
|   |   |   |   |       007.png
|   |   |   |   |       007.txt
|   |   |   |   |       008.png
|   |   |   |   |       008.txt
|   |   |   |   |       009.png
|   |   |   |   |       009.txt
|   |   |   |   |       010.png
|   |   |   |   |       010.txt
|   |   |   |   |       011.png
|   |   |   |   |       011.txt
|   |   |   |   |       012.png
|   |   |   |   |       012.txt
|   |   |   |   |       013.png
|   |   |   |   |       013.txt
|   |   |   |   |       014.png
|   |   |   |   |       014.txt
|   |   |   |   |       015.png
|   |   |   |   |       015.txt
|   |   |   |   |       016.png
|   |   |   |   |       016.txt
|   |   |   |   |       017.png
|   |   |   |   |       017.txt
|   |   |   |   |       018.png
|   |   |   |   |       018.txt
|   |   |   |   |       019.png
|   |   |   |   |       019.txt
|   |   |   |   |       020.png
|   |   |   |   |       020.txt
|   |   |   |   |       021.png
|   |   |   |   |       021.txt
|   |   |   |   |       022.png
|   |   |   |   |       022.txt
|   |   |   |   |       summary.json
|   |   |   |   |       
|   |   |   |   \---squeeze
|   |   |   |           000.png
|   |   |   |           000.txt
|   |   |   |           001.png
|   |   |   |           001.txt
|   |   |   |           002.png
|   |   |   |           002.txt
|   |   |   |           003.png
|   |   |   |           003.txt
|   |   |   |           004.png
|   |   |   |           004.txt
|   |   |   |           005.png
|   |   |   |           005.txt
|   |   |   |           006.png
|   |   |   |           006.txt
|   |   |   |           007.png
|   |   |   |           007.txt
|   |   |   |           008.png
|   |   |   |           008.txt
|   |   |   |           009.png
|   |   |   |           009.txt
|   |   |   |           010.png
|   |   |   |           010.txt
|   |   |   |           011.png
|   |   |   |           011.txt
|   |   |   |           012.png
|   |   |   |           012.txt
|   |   |   |           013.png
|   |   |   |           013.txt
|   |   |   |           014.png
|   |   |   |           014.txt
|   |   |   |           015.png
|   |   |   |           015.txt
|   |   |   |           016.png
|   |   |   |           016.txt
|   |   |   |           017.png
|   |   |   |           017.txt
|   |   |   |           018.png
|   |   |   |           018.txt
|   |   |   |           019.png
|   |   |   |           019.txt
|   |   |   |           summary.json
|   |   |   |           
|   |   |   \---train
|   |   |       \---good
|   |   |               000.png
|   |   |               000.txt
|   |   |               001.png
|   |   |               001.txt
|   |   |               002.png
|   |   |               002.txt
|   |   |               003.png
|   |   |               003.txt
|   |   |               004.png
|   |   |               004.txt
|   |   |               005.png
|   |   |               005.txt
|   |   |               006.png
|   |   |               006.txt
|   |   |               007.png
|   |   |               007.txt
|   |   |               008.png
|   |   |               008.txt
|   |   |               009.png
|   |   |               009.txt
|   |   |               010.png
|   |   |               010.txt
|   |   |               011.png
|   |   |               011.txt
|   |   |               012.png
|   |   |               012.txt
|   |   |               013.png
|   |   |               013.txt
|   |   |               014.png
|   |   |               014.txt
|   |   |               015.png
|   |   |               015.txt
|   |   |               016.png
|   |   |               016.txt
|   |   |               017.png
|   |   |               017.txt
|   |   |               018.png
|   |   |               018.txt
|   |   |               019.png
|   |   |               019.txt
|   |   |               020.png
|   |   |               020.txt
|   |   |               021.png
|   |   |               021.txt
|   |   |               022.png
|   |   |               022.txt
|   |   |               023.png
|   |   |               023.txt
|   |   |               024.png
|   |   |               024.txt
|   |   |               025.png
|   |   |               025.txt
|   |   |               026.png
|   |   |               026.txt
|   |   |               027.png
|   |   |               027.txt
|   |   |               028.png
|   |   |               028.txt
|   |   |               029.png
|   |   |               029.txt
|   |   |               030.png
|   |   |               030.txt
|   |   |               031.png
|   |   |               031.txt
|   |   |               032.png
|   |   |               032.txt
|   |   |               033.png
|   |   |               033.txt
|   |   |               034.png
|   |   |               034.txt
|   |   |               035.png
|   |   |               035.txt
|   |   |               036.png
|   |   |               036.txt
|   |   |               037.png
|   |   |               037.txt
|   |   |               038.png
|   |   |               038.txt
|   |   |               039.png
|   |   |               039.txt
|   |   |               040.png
|   |   |               040.txt
|   |   |               041.png
|   |   |               041.txt
|   |   |               042.png
|   |   |               042.txt
|   |   |               043.png
|   |   |               043.txt
|   |   |               044.png
|   |   |               044.txt
|   |   |               045.png
|   |   |               045.txt
|   |   |               046.png
|   |   |               046.txt
|   |   |               047.png
|   |   |               047.txt
|   |   |               048.png
|   |   |               048.txt
|   |   |               049.png
|   |   |               049.txt
|   |   |               050.png
|   |   |               050.txt
|   |   |               051.png
|   |   |               051.txt
|   |   |               052.png
|   |   |               052.txt
|   |   |               053.png
|   |   |               053.txt
|   |   |               054.png
|   |   |               054.txt
|   |   |               055.png
|   |   |               055.txt
|   |   |               056.png
|   |   |               056.txt
|   |   |               057.png
|   |   |               057.txt
|   |   |               058.png
|   |   |               058.txt
|   |   |               059.png
|   |   |               059.txt
|   |   |               060.png
|   |   |               060.txt
|   |   |               061.png
|   |   |               061.txt
|   |   |               062.png
|   |   |               062.txt
|   |   |               063.png
|   |   |               063.txt
|   |   |               064.png
|   |   |               064.txt
|   |   |               065.png
|   |   |               065.txt
|   |   |               066.png
|   |   |               066.txt
|   |   |               067.png
|   |   |               067.txt
|   |   |               068.png
|   |   |               068.txt
|   |   |               069.png
|   |   |               069.txt
|   |   |               070.png
|   |   |               070.txt
|   |   |               071.png
|   |   |               071.txt
|   |   |               072.png
|   |   |               072.txt
|   |   |               073.png
|   |   |               073.txt
|   |   |               074.png
|   |   |               074.txt
|   |   |               075.png
|   |   |               075.txt
|   |   |               076.png
|   |   |               076.txt
|   |   |               077.png
|   |   |               077.txt
|   |   |               078.png
|   |   |               078.txt
|   |   |               079.png
|   |   |               079.txt
|   |   |               080.png
|   |   |               080.txt
|   |   |               081.png
|   |   |               081.txt
|   |   |               082.png
|   |   |               082.txt
|   |   |               083.png
|   |   |               083.txt
|   |   |               084.png
|   |   |               084.txt
|   |   |               085.png
|   |   |               085.txt
|   |   |               086.png
|   |   |               086.txt
|   |   |               087.png
|   |   |               087.txt
|   |   |               088.png
|   |   |               088.txt
|   |   |               089.png
|   |   |               089.txt
|   |   |               090.png
|   |   |               090.txt
|   |   |               091.png
|   |   |               091.txt
|   |   |               092.png
|   |   |               092.txt
|   |   |               093.png
|   |   |               093.txt
|   |   |               094.png
|   |   |               094.txt
|   |   |               095.png
|   |   |               095.txt
|   |   |               096.png
|   |   |               096.txt
|   |   |               097.png
|   |   |               097.txt
|   |   |               098.png
|   |   |               098.txt
|   |   |               099.png
|   |   |               099.txt
|   |   |               100.png
|   |   |               100.txt
|   |   |               101.png
|   |   |               101.txt
|   |   |               102.png
|   |   |               102.txt
|   |   |               103.png
|   |   |               103.txt
|   |   |               104.png
|   |   |               104.txt
|   |   |               105.png
|   |   |               105.txt
|   |   |               106.png
|   |   |               106.txt
|   |   |               107.png
|   |   |               107.txt
|   |   |               108.png
|   |   |               108.txt
|   |   |               109.png
|   |   |               109.txt
|   |   |               110.png
|   |   |               110.txt
|   |   |               111.png
|   |   |               111.txt
|   |   |               112.png
|   |   |               112.txt
|   |   |               113.png
|   |   |               113.txt
|   |   |               114.png
|   |   |               114.txt
|   |   |               115.png
|   |   |               115.txt
|   |   |               116.png
|   |   |               116.txt
|   |   |               117.png
|   |   |               117.txt
|   |   |               118.png
|   |   |               118.txt
|   |   |               119.png
|   |   |               119.txt
|   |   |               120.png
|   |   |               120.txt
|   |   |               121.png
|   |   |               121.txt
|   |   |               122.png
|   |   |               122.txt
|   |   |               123.png
|   |   |               123.txt
|   |   |               124.png
|   |   |               124.txt
|   |   |               125.png
|   |   |               125.txt
|   |   |               126.png
|   |   |               126.txt
|   |   |               127.png
|   |   |               127.txt
|   |   |               128.png
|   |   |               128.txt
|   |   |               129.png
|   |   |               129.txt
|   |   |               130.png
|   |   |               130.txt
|   |   |               131.png
|   |   |               131.txt
|   |   |               132.png
|   |   |               132.txt
|   |   |               133.png
|   |   |               133.txt
|   |   |               134.png
|   |   |               134.txt
|   |   |               135.png
|   |   |               135.txt
|   |   |               136.png
|   |   |               136.txt
|   |   |               137.png
|   |   |               137.txt
|   |   |               138.png
|   |   |               138.txt
|   |   |               139.png
|   |   |               139.txt
|   |   |               140.png
|   |   |               140.txt
|   |   |               141.png
|   |   |               141.txt
|   |   |               142.png
|   |   |               142.txt
|   |   |               143.png
|   |   |               143.txt
|   |   |               144.png
|   |   |               144.txt
|   |   |               145.png
|   |   |               145.txt
|   |   |               146.png
|   |   |               146.txt
|   |   |               147.png
|   |   |               147.txt
|   |   |               148.png
|   |   |               148.txt
|   |   |               149.png
|   |   |               149.txt
|   |   |               150.png
|   |   |               150.txt
|   |   |               151.png
|   |   |               151.txt
|   |   |               152.png
|   |   |               152.txt
|   |   |               153.png
|   |   |               153.txt
|   |   |               154.png
|   |   |               154.txt
|   |   |               155.png
|   |   |               155.txt
|   |   |               156.png
|   |   |               156.txt
|   |   |               157.png
|   |   |               157.txt
|   |   |               158.png
|   |   |               158.txt
|   |   |               159.png
|   |   |               159.txt
|   |   |               160.png
|   |   |               160.txt
|   |   |               161.png
|   |   |               161.txt
|   |   |               162.png
|   |   |               162.txt
|   |   |               163.png
|   |   |               163.txt
|   |   |               164.png
|   |   |               164.txt
|   |   |               165.png
|   |   |               165.txt
|   |   |               166.png
|   |   |               166.txt
|   |   |               167.png
|   |   |               167.txt
|   |   |               168.png
|   |   |               168.txt
|   |   |               169.png
|   |   |               169.txt
|   |   |               170.png
|   |   |               170.txt
|   |   |               171.png
|   |   |               171.txt
|   |   |               172.png
|   |   |               172.txt
|   |   |               173.png
|   |   |               173.txt
|   |   |               174.png
|   |   |               174.txt
|   |   |               175.png
|   |   |               175.txt
|   |   |               176.png
|   |   |               176.txt
|   |   |               177.png
|   |   |               177.txt
|   |   |               178.png
|   |   |               178.txt
|   |   |               179.png
|   |   |               179.txt
|   |   |               180.png
|   |   |               180.txt
|   |   |               181.png
|   |   |               181.txt
|   |   |               182.png
|   |   |               182.txt
|   |   |               183.png
|   |   |               183.txt
|   |   |               184.png
|   |   |               184.txt
|   |   |               185.png
|   |   |               185.txt
|   |   |               186.png
|   |   |               186.txt
|   |   |               187.png
|   |   |               187.txt
|   |   |               188.png
|   |   |               188.txt
|   |   |               189.png
|   |   |               189.txt
|   |   |               190.png
|   |   |               190.txt
|   |   |               191.png
|   |   |               191.txt
|   |   |               192.png
|   |   |               192.txt
|   |   |               193.png
|   |   |               193.txt
|   |   |               194.png
|   |   |               194.txt
|   |   |               195.png
|   |   |               195.txt
|   |   |               196.png
|   |   |               196.txt
|   |   |               197.png
|   |   |               197.txt
|   |   |               198.png
|   |   |               198.txt
|   |   |               199.png
|   |   |               199.txt
|   |   |               200.png
|   |   |               200.txt
|   |   |               201.png
|   |   |               201.txt
|   |   |               202.png
|   |   |               202.txt
|   |   |               203.png
|   |   |               203.txt
|   |   |               204.png
|   |   |               204.txt
|   |   |               205.png
|   |   |               205.txt
|   |   |               206.png
|   |   |               206.txt
|   |   |               207.png
|   |   |               207.txt
|   |   |               208.png
|   |   |               208.txt
|   |   |               209.png
|   |   |               209.txt
|   |   |               210.png
|   |   |               210.txt
|   |   |               211.png
|   |   |               211.txt
|   |   |               212.png
|   |   |               212.txt
|   |   |               213.png
|   |   |               213.txt
|   |   |               214.png
|   |   |               214.txt
|   |   |               215.png
|   |   |               215.txt
|   |   |               216.png
|   |   |               216.txt
|   |   |               217.png
|   |   |               217.txt
|   |   |               218.png
|   |   |               218.txt
|   |   |               summary.json
|   |   |               
|   |   +---carpet
|   |   |   |   license.txt
|   |   |   |   normal_captions_index.json
|   |   |   |   readme.txt
|   |   |   |   
|   |   |   +---ground_truth
|   |   |   |   +---color
|   |   |   |   |       000_mask.png
|   |   |   |   |       001_mask.png
|   |   |   |   |       002_mask.png
|   |   |   |   |       003_mask.png
|   |   |   |   |       004_mask.png
|   |   |   |   |       005_mask.png
|   |   |   |   |       006_mask.png
|   |   |   |   |       007_mask.png
|   |   |   |   |       008_mask.png
|   |   |   |   |       009_mask.png
|   |   |   |   |       010_mask.png
|   |   |   |   |       011_mask.png
|   |   |   |   |       012_mask.png
|   |   |   |   |       013_mask.png
|   |   |   |   |       014_mask.png
|   |   |   |   |       015_mask.png
|   |   |   |   |       016_mask.png
|   |   |   |   |       017_mask.png
|   |   |   |   |       018_mask.png
|   |   |   |   |       
|   |   |   |   +---cut
|   |   |   |   |       000_mask.png
|   |   |   |   |       001_mask.png
|   |   |   |   |       002_mask.png
|   |   |   |   |       003_mask.png
|   |   |   |   |       004_mask.png
|   |   |   |   |       005_mask.png
|   |   |   |   |       006_mask.png
|   |   |   |   |       007_mask.png
|   |   |   |   |       008_mask.png
|   |   |   |   |       009_mask.png
|   |   |   |   |       010_mask.png
|   |   |   |   |       011_mask.png
|   |   |   |   |       012_mask.png
|   |   |   |   |       013_mask.png
|   |   |   |   |       014_mask.png
|   |   |   |   |       015_mask.png
|   |   |   |   |       016_mask.png
|   |   |   |   |       
|   |   |   |   +---hole
|   |   |   |   |       000_mask.png
|   |   |   |   |       001_mask.png
|   |   |   |   |       002_mask.png
|   |   |   |   |       003_mask.png
|   |   |   |   |       004_mask.png
|   |   |   |   |       005_mask.png
|   |   |   |   |       006_mask.png
|   |   |   |   |       007_mask.png
|   |   |   |   |       008_mask.png
|   |   |   |   |       009_mask.png
|   |   |   |   |       010_mask.png
|   |   |   |   |       011_mask.png
|   |   |   |   |       012_mask.png
|   |   |   |   |       013_mask.png
|   |   |   |   |       014_mask.png
|   |   |   |   |       015_mask.png
|   |   |   |   |       016_mask.png
|   |   |   |   |       
|   |   |   |   +---metal_contamination
|   |   |   |   |       000_mask.png
|   |   |   |   |       001_mask.png
|   |   |   |   |       002_mask.png
|   |   |   |   |       003_mask.png
|   |   |   |   |       004_mask.png
|   |   |   |   |       005_mask.png
|   |   |   |   |       006_mask.png
|   |   |   |   |       007_mask.png
|   |   |   |   |       008_mask.png
|   |   |   |   |       009_mask.png
|   |   |   |   |       010_mask.png
|   |   |   |   |       011_mask.png
|   |   |   |   |       012_mask.png
|   |   |   |   |       013_mask.png
|   |   |   |   |       014_mask.png
|   |   |   |   |       015_mask.png
|   |   |   |   |       016_mask.png
|   |   |   |   |       
|   |   |   |   \---thread
|   |   |   |           000_mask.png
|   |   |   |           001_mask.png
|   |   |   |           002_mask.png
|   |   |   |           003_mask.png
|   |   |   |           004_mask.png
|   |   |   |           005_mask.png
|   |   |   |           006_mask.png
|   |   |   |           007_mask.png
|   |   |   |           008_mask.png
|   |   |   |           009_mask.png
|   |   |   |           010_mask.png
|   |   |   |           011_mask.png
|   |   |   |           012_mask.png
|   |   |   |           013_mask.png
|   |   |   |           014_mask.png
|   |   |   |           015_mask.png
|   |   |   |           016_mask.png
|   |   |   |           017_mask.png
|   |   |   |           018_mask.png
|   |   |   |           
|   |   |   +---test
|   |   |   |   +---color
|   |   |   |   |       000.png
|   |   |   |   |       000.txt
|   |   |   |   |       001.png
|   |   |   |   |       001.txt
|   |   |   |   |       002.png
|   |   |   |   |       002.txt
|   |   |   |   |       003.png
|   |   |   |   |       003.txt
|   |   |   |   |       004.png
|   |   |   |   |       004.txt
|   |   |   |   |       005.png
|   |   |   |   |       005.txt
|   |   |   |   |       006.png
|   |   |   |   |       006.txt
|   |   |   |   |       007.png
|   |   |   |   |       007.txt
|   |   |   |   |       008.png
|   |   |   |   |       008.txt
|   |   |   |   |       009.png
|   |   |   |   |       009.txt
|   |   |   |   |       010.png
|   |   |   |   |       010.txt
|   |   |   |   |       011.png
|   |   |   |   |       011.txt
|   |   |   |   |       012.png
|   |   |   |   |       012.txt
|   |   |   |   |       013.png
|   |   |   |   |       013.txt
|   |   |   |   |       014.png
|   |   |   |   |       014.txt
|   |   |   |   |       015.png
|   |   |   |   |       015.txt
|   |   |   |   |       016.png
|   |   |   |   |       016.txt
|   |   |   |   |       017.png
|   |   |   |   |       017.txt
|   |   |   |   |       018.png
|   |   |   |   |       018.txt
|   |   |   |   |       summary.json
|   |   |   |   |       
|   |   |   |   +---cut
|   |   |   |   |       000.png
|   |   |   |   |       000.txt
|   |   |   |   |       001.png
|   |   |   |   |       001.txt
|   |   |   |   |       002.png
|   |   |   |   |       002.txt
|   |   |   |   |       003.png
|   |   |   |   |       003.txt
|   |   |   |   |       004.png
|   |   |   |   |       004.txt
|   |   |   |   |       005.png
|   |   |   |   |       005.txt
|   |   |   |   |       006.png
|   |   |   |   |       006.txt
|   |   |   |   |       007.png
|   |   |   |   |       007.txt
|   |   |   |   |       008.png
|   |   |   |   |       008.txt
|   |   |   |   |       009.png
|   |   |   |   |       009.txt
|   |   |   |   |       010.png
|   |   |   |   |       010.txt
|   |   |   |   |       011.png
|   |   |   |   |       011.txt
|   |   |   |   |       012.png
|   |   |   |   |       012.txt
|   |   |   |   |       013.png
|   |   |   |   |       013.txt
|   |   |   |   |       014.png
|   |   |   |   |       014.txt
|   |   |   |   |       015.png
|   |   |   |   |       015.txt
|   |   |   |   |       016.png
|   |   |   |   |       016.txt
|   |   |   |   |       summary.json
|   |   |   |   |       
|   |   |   |   +---good
|   |   |   |   |       000.png
|   |   |   |   |       000.txt
|   |   |   |   |       001.png
|   |   |   |   |       001.txt
|   |   |   |   |       002.png
|   |   |   |   |       002.txt
|   |   |   |   |       003.png
|   |   |   |   |       003.txt
|   |   |   |   |       004.png
|   |   |   |   |       004.txt
|   |   |   |   |       005.png
|   |   |   |   |       005.txt
|   |   |   |   |       006.png
|   |   |   |   |       006.txt
|   |   |   |   |       007.png
|   |   |   |   |       007.txt
|   |   |   |   |       008.png
|   |   |   |   |       008.txt
|   |   |   |   |       009.png
|   |   |   |   |       009.txt
|   |   |   |   |       010.png
|   |   |   |   |       010.txt
|   |   |   |   |       011.png
|   |   |   |   |       011.txt
|   |   |   |   |       012.png
|   |   |   |   |       012.txt
|   |   |   |   |       013.png
|   |   |   |   |       013.txt
|   |   |   |   |       014.png
|   |   |   |   |       014.txt
|   |   |   |   |       015.png
|   |   |   |   |       015.txt
|   |   |   |   |       016.png
|   |   |   |   |       016.txt
|   |   |   |   |       017.png
|   |   |   |   |       017.txt
|   |   |   |   |       018.png
|   |   |   |   |       018.txt
|   |   |   |   |       019.png
|   |   |   |   |       019.txt
|   |   |   |   |       020.png
|   |   |   |   |       020.txt
|   |   |   |   |       021.png
|   |   |   |   |       021.txt
|   |   |   |   |       022.png
|   |   |   |   |       022.txt
|   |   |   |   |       023.png
|   |   |   |   |       023.txt
|   |   |   |   |       024.png
|   |   |   |   |       024.txt
|   |   |   |   |       025.png
|   |   |   |   |       025.txt
|   |   |   |   |       026.png
|   |   |   |   |       026.txt
|   |   |   |   |       027.png
|   |   |   |   |       027.txt
|   |   |   |   |       summary.json
|   |   |   |   |       
|   |   |   |   +---hole
|   |   |   |   |       000.png
|   |   |   |   |       000.txt
|   |   |   |   |       001.png
|   |   |   |   |       001.txt
|   |   |   |   |       002.png
|   |   |   |   |       002.txt
|   |   |   |   |       003.png
|   |   |   |   |       003.txt
|   |   |   |   |       004.png
|   |   |   |   |       004.txt
|   |   |   |   |       005.png
|   |   |   |   |       005.txt
|   |   |   |   |       006.png
|   |   |   |   |       006.txt
|   |   |   |   |       007.png
|   |   |   |   |       007.txt
|   |   |   |   |       008.png
|   |   |   |   |       008.txt
|   |   |   |   |       009.png
|   |   |   |   |       009.txt
|   |   |   |   |       010.png
|   |   |   |   |       010.txt
|   |   |   |   |       011.png
|   |   |   |   |       011.txt
|   |   |   |   |       012.png
|   |   |   |   |       012.txt
|   |   |   |   |       013.png
|   |   |   |   |       013.txt
|   |   |   |   |       014.png
|   |   |   |   |       014.txt
|   |   |   |   |       015.png
|   |   |   |   |       015.txt
|   |   |   |   |       016.png
|   |   |   |   |       016.txt
|   |   |   |   |       summary.json
|   |   |   |   |       
|   |   |   |   +---metal_contamination
|   |   |   |   |       000.png
|   |   |   |   |       000.txt
|   |   |   |   |       001.png
|   |   |   |   |       001.txt
|   |   |   |   |       002.png
|   |   |   |   |       002.txt
|   |   |   |   |       003.png
|   |   |   |   |       003.txt
|   |   |   |   |       004.png
|   |   |   |   |       004.txt
|   |   |   |   |       005.png
|   |   |   |   |       005.txt
|   |   |   |   |       006.png
|   |   |   |   |       006.txt
|   |   |   |   |       007.png
|   |   |   |   |       007.txt
|   |   |   |   |       008.png
|   |   |   |   |       008.txt
|   |   |   |   |       009.png
|   |   |   |   |       009.txt
|   |   |   |   |       010.png
|   |   |   |   |       010.txt
|   |   |   |   |       011.png
|   |   |   |   |       011.txt
|   |   |   |   |       012.png
|   |   |   |   |       012.txt
|   |   |   |   |       013.png
|   |   |   |   |       013.txt
|   |   |   |   |       014.png
|   |   |   |   |       014.txt
|   |   |   |   |       015.png
|   |   |   |   |       015.txt
|   |   |   |   |       016.png
|   |   |   |   |       016.txt
|   |   |   |   |       summary.json
|   |   |   |   |       
|   |   |   |   \---thread
|   |   |   |           000.png
|   |   |   |           000.txt
|   |   |   |           001.png
|   |   |   |           001.txt
|   |   |   |           002.png
|   |   |   |           002.txt
|   |   |   |           003.png
|   |   |   |           003.txt
|   |   |   |           004.png
|   |   |   |           004.txt
|   |   |   |           005.png
|   |   |   |           005.txt
|   |   |   |           006.png
|   |   |   |           006.txt
|   |   |   |           007.png
|   |   |   |           007.txt
|   |   |   |           008.png
|   |   |   |           008.txt
|   |   |   |           009.png
|   |   |   |           009.txt
|   |   |   |           010.png
|   |   |   |           010.txt
|   |   |   |           011.png
|   |   |   |           011.txt
|   |   |   |           012.png
|   |   |   |           012.txt
|   |   |   |           013.png
|   |   |   |           013.txt
|   |   |   |           014.png
|   |   |   |           014.txt
|   |   |   |           015.png
|   |   |   |           015.txt
|   |   |   |           016.png
|   |   |   |           016.txt
|   |   |   |           017.png
|   |   |   |           017.txt
|   |   |   |           018.png
|   |   |   |           018.txt
|   |   |   |           summary.json
|   |   |   |           
|   |   |   \---train
|   |   |       \---good
|   |   |               000.png
|   |   |               000.txt
|   |   |               001.png
|   |   |               001.txt
|   |   |               002.png
|   |   |               002.txt
|   |   |               003.png
|   |   |               003.txt
|   |   |               004.png
|   |   |               004.txt
|   |   |               005.png
|   |   |               005.txt
|   |   |               006.png
|   |   |               006.txt
|   |   |               007.png
|   |   |               007.txt
|   |   |               008.png
|   |   |               008.txt
|   |   |               009.png
|   |   |               009.txt
|   |   |               010.png
|   |   |               010.txt
|   |   |               011.png
|   |   |               011.txt
|   |   |               012.png
|   |   |               012.txt
|   |   |               013.png
|   |   |               013.txt
|   |   |               014.png
|   |   |               014.txt
|   |   |               015.png
|   |   |               015.txt
|   |   |               016.png
|   |   |               016.txt
|   |   |               017.png
|   |   |               017.txt
|   |   |               018.png
|   |   |               018.txt
|   |   |               019.png
|   |   |               019.txt
|   |   |               020.png
|   |   |               020.txt
|   |   |               021.png
|   |   |               021.txt
|   |   |               022.png
|   |   |               022.txt
|   |   |               023.png
|   |   |               023.txt
|   |   |               024.png
|   |   |               024.txt
|   |   |               025.png
|   |   |               025.txt
|   |   |               026.png
|   |   |               026.txt
|   |   |               027.png
|   |   |               027.txt
|   |   |               028.png
|   |   |               028.txt
|   |   |               029.png
|   |   |               029.txt
|   |   |               030.png
|   |   |               030.txt
|   |   |               031.png
|   |   |               031.txt
|   |   |               032.png
|   |   |               032.txt
|   |   |               033.png
|   |   |               033.txt
|   |   |               034.png
|   |   |               034.txt
|   |   |               035.png
|   |   |               035.txt
|   |   |               036.png
|   |   |               036.txt
|   |   |               037.png
|   |   |               037.txt
|   |   |               038.png
|   |   |               038.txt
|   |   |               039.png
|   |   |               039.txt
|   |   |               040.png
|   |   |               040.txt
|   |   |               041.png
|   |   |               041.txt
|   |   |               042.png
|   |   |               042.txt
|   |   |               043.png
|   |   |               043.txt
|   |   |               044.png
|   |   |               044.txt
|   |   |               045.png
|   |   |               045.txt
|   |   |               046.png
|   |   |               046.txt
|   |   |               047.png
|   |   |               047.txt
|   |   |               048.png
|   |   |               048.txt
|   |   |               049.png
|   |   |               049.txt
|   |   |               050.png
|   |   |               050.txt
|   |   |               051.png
|   |   |               051.txt
|   |   |               052.png
|   |   |               052.txt
|   |   |               053.png
|   |   |               053.txt
|   |   |               054.png
|   |   |               054.txt
|   |   |               055.png
|   |   |               055.txt
|   |   |               056.png
|   |   |               056.txt
|   |   |               057.png
|   |   |               057.txt
|   |   |               058.png
|   |   |               058.txt
|   |   |               059.png
|   |   |               059.txt
|   |   |               060.png
|   |   |               060.txt
|   |   |               061.png
|   |   |               061.txt
|   |   |               062.png
|   |   |               062.txt
|   |   |               063.png
|   |   |               063.txt
|   |   |               064.png
|   |   |               064.txt
|   |   |               065.png
|   |   |               065.txt
|   |   |               066.png
|   |   |               066.txt
|   |   |               067.png
|   |   |               067.txt
|   |   |               068.png
|   |   |               068.txt
|   |   |               069.png
|   |   |               069.txt
|   |   |               070.png
|   |   |               070.txt
|   |   |               071.png
|   |   |               071.txt
|   |   |               072.png
|   |   |               072.txt
|   |   |               073.png
|   |   |               073.txt
|   |   |               074.png
|   |   |               074.txt
|   |   |               075.png
|   |   |               075.txt
|   |   |               076.png
|   |   |               076.txt
|   |   |               077.png
|   |   |               077.txt
|   |   |               078.png
|   |   |               078.txt
|   |   |               079.png
|   |   |               079.txt
|   |   |               080.png
|   |   |               080.txt
|   |   |               081.png
|   |   |               081.txt
|   |   |               082.png
|   |   |               082.txt
|   |   |               083.png
|   |   |               083.txt
|   |   |               084.png
|   |   |               084.txt
|   |   |               085.png
|   |   |               085.txt
|   |   |               086.png
|   |   |               086.txt
|   |   |               087.png
|   |   |               087.txt
|   |   |               088.png
|   |   |               088.txt
|   |   |               089.png
|   |   |               089.txt
|   |   |               090.png
|   |   |               090.txt
|   |   |               091.png
|   |   |               091.txt
|   |   |               092.png
|   |   |               092.txt
|   |   |               093.png
|   |   |               093.txt
|   |   |               094.png
|   |   |               094.txt
|   |   |               095.png
|   |   |               095.txt
|   |   |               096.png
|   |   |               096.txt
|   |   |               097.png
|   |   |               097.txt
|   |   |               098.png
|   |   |               098.txt
|   |   |               099.png
|   |   |               099.txt
|   |   |               100.png
|   |   |               100.txt
|   |   |               101.png
|   |   |               101.txt
|   |   |               102.png
|   |   |               102.txt
|   |   |               103.png
|   |   |               103.txt
|   |   |               104.png
|   |   |               104.txt
|   |   |               105.png
|   |   |               105.txt
|   |   |               106.png
|   |   |               106.txt
|   |   |               107.png
|   |   |               107.txt
|   |   |               108.png
|   |   |               108.txt
|   |   |               109.png
|   |   |               109.txt
|   |   |               110.png
|   |   |               110.txt
|   |   |               111.png
|   |   |               111.txt
|   |   |               112.png
|   |   |               112.txt
|   |   |               113.png
|   |   |               113.txt
|   |   |               114.png
|   |   |               114.txt
|   |   |               115.png
|   |   |               115.txt
|   |   |               116.png
|   |   |               116.txt
|   |   |               117.png
|   |   |               117.txt
|   |   |               118.png
|   |   |               118.txt
|   |   |               119.png
|   |   |               119.txt
|   |   |               120.png
|   |   |               120.txt
|   |   |               121.png
|   |   |               121.txt
|   |   |               122.png
|   |   |               122.txt
|   |   |               123.png
|   |   |               123.txt
|   |   |               124.png
|   |   |               124.txt
|   |   |               125.png
|   |   |               125.txt
|   |   |               126.png
|   |   |               126.txt
|   |   |               127.png
|   |   |               127.txt
|   |   |               128.png
|   |   |               128.txt
|   |   |               129.png
|   |   |               129.txt
|   |   |               130.png
|   |   |               130.txt
|   |   |               131.png
|   |   |               131.txt
|   |   |               132.png
|   |   |               132.txt
|   |   |               133.png
|   |   |               133.txt
|   |   |               134.png
|   |   |               134.txt
|   |   |               135.png
|   |   |               135.txt
|   |   |               136.png
|   |   |               136.txt
|   |   |               137.png
|   |   |               137.txt
|   |   |               138.png
|   |   |               138.txt
|   |   |               139.png
|   |   |               139.txt
|   |   |               140.png
|   |   |               140.txt
|   |   |               141.png
|   |   |               141.txt
|   |   |               142.png
|   |   |               142.txt
|   |   |               143.png
|   |   |               143.txt
|   |   |               144.png
|   |   |               144.txt
|   |   |               145.png
|   |   |               145.txt
|   |   |               146.png
|   |   |               146.txt
|   |   |               147.png
|   |   |               147.txt
|   |   |               148.png
|   |   |               148.txt
|   |   |               149.png
|   |   |               149.txt
|   |   |               150.png
|   |   |               150.txt
|   |   |               151.png
|   |   |               151.txt
|   |   |               152.png
|   |   |               152.txt
|   |   |               153.png
|   |   |               153.txt
|   |   |               154.png
|   |   |               154.txt
|   |   |               155.png
|   |   |               155.txt
|   |   |               156.png
|   |   |               156.txt
|   |   |               157.png
|   |   |               157.txt
|   |   |               158.png
|   |   |               158.txt
|   |   |               159.png
|   |   |               159.txt
|   |   |               160.png
|   |   |               160.txt
|   |   |               161.png
|   |   |               161.txt
|   |   |               162.png
|   |   |               162.txt
|   |   |               163.png
|   |   |               163.txt
|   |   |               164.png
|   |   |               164.txt
|   |   |               165.png
|   |   |               165.txt
|   |   |               166.png
|   |   |               166.txt
|   |   |               167.png
|   |   |               167.txt
|   |   |               168.png
|   |   |               168.txt
|   |   |               169.png
|   |   |               169.txt
|   |   |               170.png
|   |   |               170.txt
|   |   |               171.png
|   |   |               171.txt
|   |   |               172.png
|   |   |               172.txt
|   |   |               173.png
|   |   |               173.txt
|   |   |               174.png
|   |   |               174.txt
|   |   |               175.png
|   |   |               175.txt
|   |   |               176.png
|   |   |               176.txt
|   |   |               177.png
|   |   |               177.txt
|   |   |               178.png
|   |   |               178.txt
|   |   |               179.png
|   |   |               179.txt
|   |   |               180.png
|   |   |               180.txt
|   |   |               181.png
|   |   |               181.txt
|   |   |               182.png
|   |   |               182.txt
|   |   |               183.png
|   |   |               183.txt
|   |   |               184.png
|   |   |               184.txt
|   |   |               185.png
|   |   |               185.txt
|   |   |               186.png
|   |   |               186.txt
|   |   |               187.png
|   |   |               187.txt
|   |   |               188.png
|   |   |               188.txt
|   |   |               189.png
|   |   |               189.txt
|   |   |               190.png
|   |   |               190.txt
|   |   |               191.png
|   |   |               191.txt
|   |   |               192.png
|   |   |               192.txt
|   |   |               193.png
|   |   |               193.txt
|   |   |               194.png
|   |   |               194.txt
|   |   |               195.png
|   |   |               195.txt
|   |   |               196.png
|   |   |               196.txt
|   |   |               197.png
|   |   |               197.txt
|   |   |               198.png
|   |   |               198.txt
|   |   |               199.png
|   |   |               199.txt
|   |   |               200.png
|   |   |               200.txt
|   |   |               201.png
|   |   |               201.txt
|   |   |               202.png
|   |   |               202.txt
|   |   |               203.png
|   |   |               203.txt
|   |   |               204.png
|   |   |               204.txt
|   |   |               205.png
|   |   |               205.txt
|   |   |               206.png
|   |   |               206.txt
|   |   |               207.png
|   |   |               207.txt
|   |   |               208.png
|   |   |               208.txt
|   |   |               209.png
|   |   |               209.txt
|   |   |               210.png
|   |   |               210.txt
|   |   |               211.png
|   |   |               211.txt
|   |   |               212.png
|   |   |               212.txt
|   |   |               213.png
|   |   |               213.txt
|   |   |               214.png
|   |   |               214.txt
|   |   |               215.png
|   |   |               215.txt
|   |   |               216.png
|   |   |               216.txt
|   |   |               217.png
|   |   |               217.txt
|   |   |               218.png
|   |   |               218.txt
|   |   |               219.png
|   |   |               219.txt
|   |   |               220.png
|   |   |               220.txt
|   |   |               221.png
|   |   |               221.txt
|   |   |               222.png
|   |   |               222.txt
|   |   |               223.png
|   |   |               223.txt
|   |   |               224.png
|   |   |               224.txt
|   |   |               225.png
|   |   |               225.txt
|   |   |               226.png
|   |   |               226.txt
|   |   |               227.png
|   |   |               227.txt
|   |   |               228.png
|   |   |               228.txt
|   |   |               229.png
|   |   |               229.txt
|   |   |               230.png
|   |   |               230.txt
|   |   |               231.png
|   |   |               231.txt
|   |   |               232.png
|   |   |               232.txt
|   |   |               233.png
|   |   |               233.txt
|   |   |               234.png
|   |   |               234.txt
|   |   |               235.png
|   |   |               235.txt
|   |   |               236.png
|   |   |               236.txt
|   |   |               237.png
|   |   |               237.txt
|   |   |               238.png
|   |   |               238.txt
|   |   |               239.png
|   |   |               239.txt
|   |   |               240.png
|   |   |               240.txt
|   |   |               241.png
|   |   |               241.txt
|   |   |               242.png
|   |   |               242.txt
|   |   |               243.png
|   |   |               243.txt
|   |   |               244.png
|   |   |               244.txt
|   |   |               245.png
|   |   |               245.txt
|   |   |               246.png
|   |   |               246.txt
|   |   |               247.png
|   |   |               247.txt
|   |   |               248.png
|   |   |               248.txt
|   |   |               249.png
|   |   |               249.txt
|   |   |               250.png
|   |   |               250.txt
|   |   |               251.png
|   |   |               251.txt
|   |   |               252.png
|   |   |               252.txt
|   |   |               253.png
|   |   |               253.txt
|   |   |               254.png
|   |   |               254.txt
|   |   |               255.png
|   |   |               255.txt
|   |   |               256.png
|   |   |               256.txt
|   |   |               257.png
|   |   |               257.txt
|   |   |               258.png
|   |   |               258.txt
|   |   |               259.png
|   |   |               259.txt
|   |   |               260.png
|   |   |               260.txt
|   |   |               261.png
|   |   |               261.txt
|   |   |               262.png
|   |   |               262.txt
|   |   |               263.png
|   |   |               263.txt
|   |   |               264.png
|   |   |               264.txt
|   |   |               265.png
|   |   |               265.txt
|   |   |               266.png
|   |   |               266.txt
|   |   |               267.png
|   |   |               267.txt
|   |   |               268.png
|   |   |               268.txt
|   |   |               269.png
|   |   |               269.txt
|   |   |               270.png
|   |   |               270.txt
|   |   |               271.png
|   |   |               271.txt
|   |   |               272.png
|   |   |               272.txt
|   |   |               273.png
|   |   |               273.txt
|   |   |               274.png
|   |   |               274.txt
|   |   |               275.png
|   |   |               275.txt
|   |   |               276.png
|   |   |               276.txt
|   |   |               277.png
|   |   |               277.txt
|   |   |               278.png
|   |   |               278.txt
|   |   |               279.png
|   |   |               279.txt
|   |   |               summary.json
|   |   |               
|   |   +---grid
|   |   |   |   license.txt
|   |   |   |   normal_captions_index.json
|   |   |   |   readme.txt
|   |   |   |   
|   |   |   +---ground_truth
|   |   |   |   +---bent
|   |   |   |   |       000_mask.png
|   |   |   |   |       001_mask.png
|   |   |   |   |       002_mask.png
|   |   |   |   |       003_mask.png
|   |   |   |   |       004_mask.png
|   |   |   |   |       005_mask.png
|   |   |   |   |       006_mask.png
|   |   |   |   |       007_mask.png
|   |   |   |   |       008_mask.png
|   |   |   |   |       009_mask.png
|   |   |   |   |       010_mask.png
|   |   |   |   |       011_mask.png
|   |   |   |   |       
|   |   |   |   +---broken
|   |   |   |   |       000_mask.png
|   |   |   |   |       001_mask.png
|   |   |   |   |       002_mask.png
|   |   |   |   |       003_mask.png
|   |   |   |   |       004_mask.png
|   |   |   |   |       005_mask.png
|   |   |   |   |       006_mask.png
|   |   |   |   |       007_mask.png
|   |   |   |   |       008_mask.png
|   |   |   |   |       009_mask.png
|   |   |   |   |       010_mask.png
|   |   |   |   |       011_mask.png
|   |   |   |   |       
|   |   |   |   +---glue
|   |   |   |   |       000_mask.png
|   |   |   |   |       001_mask.png
|   |   |   |   |       002_mask.png
|   |   |   |   |       003_mask.png
|   |   |   |   |       004_mask.png
|   |   |   |   |       005_mask.png
|   |   |   |   |       006_mask.png
|   |   |   |   |       007_mask.png
|   |   |   |   |       008_mask.png
|   |   |   |   |       009_mask.png
|   |   |   |   |       010_mask.png
|   |   |   |   |       
|   |   |   |   +---metal_contamination
|   |   |   |   |       000_mask.png
|   |   |   |   |       001_mask.png
|   |   |   |   |       002_mask.png
|   |   |   |   |       003_mask.png
|   |   |   |   |       004_mask.png
|   |   |   |   |       005_mask.png
|   |   |   |   |       006_mask.png
|   |   |   |   |       007_mask.png
|   |   |   |   |       008_mask.png
|   |   |   |   |       009_mask.png
|   |   |   |   |       010_mask.png
|   |   |   |   |       
|   |   |   |   \---thread
|   |   |   |           000_mask.png
|   |   |   |           001_mask.png
|   |   |   |           002_mask.png
|   |   |   |           003_mask.png
|   |   |   |           004_mask.png
|   |   |   |           005_mask.png
|   |   |   |           006_mask.png
|   |   |   |           007_mask.png
|   |   |   |           008_mask.png
|   |   |   |           009_mask.png
|   |   |   |           010_mask.png
|   |   |   |           
|   |   |   +---test
|   |   |   |   +---bent
|   |   |   |   |       000.png
|   |   |   |   |       000.txt
|   |   |   |   |       001.png
|   |   |   |   |       001.txt
|   |   |   |   |       002.png
|   |   |   |   |       002.txt
|   |   |   |   |       003.png
|   |   |   |   |       003.txt
|   |   |   |   |       004.png
|   |   |   |   |       004.txt
|   |   |   |   |       005.png
|   |   |   |   |       005.txt
|   |   |   |   |       006.png
|   |   |   |   |       006.txt
|   |   |   |   |       007.png
|   |   |   |   |       007.txt
|   |   |   |   |       008.png
|   |   |   |   |       008.txt
|   |   |   |   |       009.png
|   |   |   |   |       009.txt
|   |   |   |   |       010.png
|   |   |   |   |       010.txt
|   |   |   |   |       011.png
|   |   |   |   |       011.txt
|   |   |   |   |       summary.json
|   |   |   |   |       
|   |   |   |   +---broken
|   |   |   |   |       000.png
|   |   |   |   |       000.txt
|   |   |   |   |       001.png
|   |   |   |   |       001.txt
|   |   |   |   |       002.png
|   |   |   |   |       002.txt
|   |   |   |   |       003.png
|   |   |   |   |       003.txt
|   |   |   |   |       004.png
|   |   |   |   |       004.txt
|   |   |   |   |       005.png
|   |   |   |   |       005.txt
|   |   |   |   |       006.png
|   |   |   |   |       006.txt
|   |   |   |   |       007.png
|   |   |   |   |       007.txt
|   |   |   |   |       008.png
|   |   |   |   |       008.txt
|   |   |   |   |       009.png
|   |   |   |   |       009.txt
|   |   |   |   |       010.png
|   |   |   |   |       010.txt
|   |   |   |   |       011.png
|   |   |   |   |       011.txt
|   |   |   |   |       summary.json
|   |   |   |   |       
|   |   |   |   +---glue
|   |   |   |   |       000.png
|   |   |   |   |       000.txt
|   |   |   |   |       001.png
|   |   |   |   |       001.txt
|   |   |   |   |       002.png
|   |   |   |   |       002.txt
|   |   |   |   |       003.png
|   |   |   |   |       003.txt
|   |   |   |   |       004.png
|   |   |   |   |       004.txt
|   |   |   |   |       005.png
|   |   |   |   |       005.txt
|   |   |   |   |       006.png
|   |   |   |   |       006.txt
|   |   |   |   |       007.png
|   |   |   |   |       007.txt
|   |   |   |   |       008.png
|   |   |   |   |       008.txt
|   |   |   |   |       009.png
|   |   |   |   |       009.txt
|   |   |   |   |       010.png
|   |   |   |   |       010.txt
|   |   |   |   |       summary.json
|   |   |   |   |       
|   |   |   |   +---good
|   |   |   |   |       000.png
|   |   |   |   |       000.txt
|   |   |   |   |       001.png
|   |   |   |   |       001.txt
|   |   |   |   |       002.png
|   |   |   |   |       002.txt
|   |   |   |   |       003.png
|   |   |   |   |       004.png
|   |   |   |   |       005.png
|   |   |   |   |       005.txt
|   |   |   |   |       006.png
|   |   |   |   |       006.txt
|   |   |   |   |       007.png
|   |   |   |   |       007.txt
|   |   |   |   |       008.png
|   |   |   |   |       008.txt
|   |   |   |   |       009.png
|   |   |   |   |       009.txt
|   |   |   |   |       010.png
|   |   |   |   |       010.txt
|   |   |   |   |       011.png
|   |   |   |   |       011.txt
|   |   |   |   |       012.png
|   |   |   |   |       012.txt
|   |   |   |   |       013.png
|   |   |   |   |       013.txt
|   |   |   |   |       014.png
|   |   |   |   |       014.txt
|   |   |   |   |       015.png
|   |   |   |   |       015.txt
|   |   |   |   |       016.png
|   |   |   |   |       016.txt
|   |   |   |   |       017.png
|   |   |   |   |       017.txt
|   |   |   |   |       018.png
|   |   |   |   |       018.txt
|   |   |   |   |       019.png
|   |   |   |   |       019.txt
|   |   |   |   |       020.png
|   |   |   |   |       020.txt
|   |   |   |   |       summary.json
|   |   |   |   |       
|   |   |   |   +---metal_contamination
|   |   |   |   |       000.png
|   |   |   |   |       000.txt
|   |   |   |   |       001.png
|   |   |   |   |       001.txt
|   |   |   |   |       002.png
|   |   |   |   |       002.txt
|   |   |   |   |       003.png
|   |   |   |   |       003.txt
|   |   |   |   |       004.png
|   |   |   |   |       004.txt
|   |   |   |   |       005.png
|   |   |   |   |       005.txt
|   |   |   |   |       006.png
|   |   |   |   |       006.txt
|   |   |   |   |       007.png
|   |   |   |   |       007.txt
|   |   |   |   |       008.png
|   |   |   |   |       008.txt
|   |   |   |   |       009.png
|   |   |   |   |       009.txt
|   |   |   |   |       010.png
|   |   |   |   |       010.txt
|   |   |   |   |       summary.json
|   |   |   |   |       
|   |   |   |   \---thread
|   |   |   |           000.png
|   |   |   |           000.txt
|   |   |   |           001.png
|   |   |   |           001.txt
|   |   |   |           002.png
|   |   |   |           002.txt
|   |   |   |           003.png
|   |   |   |           003.txt
|   |   |   |           004.png
|   |   |   |           004.txt
|   |   |   |           005.png
|   |   |   |           005.txt
|   |   |   |           006.png
|   |   |   |           006.txt
|   |   |   |           007.png
|   |   |   |           007.txt
|   |   |   |           008.png
|   |   |   |           008.txt
|   |   |   |           009.png
|   |   |   |           009.txt
|   |   |   |           010.png
|   |   |   |           010.txt
|   |   |   |           summary.json
|   |   |   |           
|   |   |   \---train
|   |   |       \---good
|   |   |               000.png
|   |   |               000.txt
|   |   |               001.png
|   |   |               001.txt
|   |   |               002.png
|   |   |               002.txt
|   |   |               003.png
|   |   |               003.txt
|   |   |               004.png
|   |   |               004.txt
|   |   |               005.png
|   |   |               005.txt
|   |   |               006.png
|   |   |               006.txt
|   |   |               007.png
|   |   |               007.txt
|   |   |               008.png
|   |   |               008.txt
|   |   |               009.png
|   |   |               009.txt
|   |   |               010.png
|   |   |               011.png
|   |   |               011.txt
|   |   |               012.png
|   |   |               012.txt
|   |   |               013.png
|   |   |               013.txt
|   |   |               014.png
|   |   |               014.txt
|   |   |               015.png
|   |   |               015.txt
|   |   |               016.png
|   |   |               016.txt
|   |   |               017.png
|   |   |               018.png
|   |   |               018.txt
|   |   |               019.png
|   |   |               019.txt
|   |   |               020.png
|   |   |               020.txt
|   |   |               021.png
|   |   |               021.txt
|   |   |               022.png
|   |   |               022.txt
|   |   |               023.png
|   |   |               023.txt
|   |   |               024.png
|   |   |               024.txt
|   |   |               025.png
|   |   |               025.txt
|   |   |               026.png
|   |   |               026.txt
|   |   |               027.png
|   |   |               027.txt
|   |   |               028.png
|   |   |               028.txt
|   |   |               029.png
|   |   |               029.txt
|   |   |               030.png
|   |   |               031.png
|   |   |               031.txt
|   |   |               032.png
|   |   |               032.txt
|   |   |               033.png
|   |   |               033.txt
|   |   |               034.png
|   |   |               034.txt
|   |   |               035.png
|   |   |               035.txt
|   |   |               036.png
|   |   |               036.txt
|   |   |               037.png
|   |   |               037.txt
|   |   |               038.png
|   |   |               038.txt
|   |   |               039.png
|   |   |               039.txt
|   |   |               040.png
|   |   |               041.png
|   |   |               041.txt
|   |   |               042.png
|   |   |               042.txt
|   |   |               043.png
|   |   |               043.txt
|   |   |               044.png
|   |   |               044.txt
|   |   |               045.png
|   |   |               045.txt
|   |   |               046.png
|   |   |               046.txt
|   |   |               047.png
|   |   |               047.txt
|   |   |               048.png
|   |   |               048.txt
|   |   |               049.png
|   |   |               049.txt
|   |   |               050.png
|   |   |               050.txt
|   |   |               051.png
|   |   |               052.png
|   |   |               052.txt
|   |   |               053.png
|   |   |               053.txt
|   |   |               054.png
|   |   |               054.txt
|   |   |               055.png
|   |   |               056.png
|   |   |               056.txt
|   |   |               057.png
|   |   |               057.txt
|   |   |               058.png
|   |   |               058.txt
|   |   |               059.png
|   |   |               059.txt
|   |   |               060.png
|   |   |               060.txt
|   |   |               061.png
|   |   |               061.txt
|   |   |               062.png
|   |   |               062.txt
|   |   |               063.png
|   |   |               063.txt
|   |   |               064.png
|   |   |               064.txt
|   |   |               065.png
|   |   |               065.txt
|   |   |               066.png
|   |   |               066.txt
|   |   |               067.png
|   |   |               067.txt
|   |   |               068.png
|   |   |               068.txt
|   |   |               069.png
|   |   |               069.txt
|   |   |               070.png
|   |   |               070.txt
|   |   |               071.png
|   |   |               071.txt
|   |   |               072.png
|   |   |               072.txt
|   |   |               073.png
|   |   |               073.txt
|   |   |               074.png
|   |   |               074.txt
|   |   |               075.png
|   |   |               075.txt
|   |   |               076.png
|   |   |               076.txt
|   |   |               077.png
|   |   |               077.txt
|   |   |               078.png
|   |   |               078.txt
|   |   |               079.png
|   |   |               079.txt
|   |   |               080.png
|   |   |               080.txt
|   |   |               081.png
|   |   |               081.txt
|   |   |               082.png
|   |   |               082.txt
|   |   |               083.png
|   |   |               083.txt
|   |   |               084.png
|   |   |               084.txt
|   |   |               085.png
|   |   |               085.txt
|   |   |               086.png
|   |   |               086.txt
|   |   |               087.png
|   |   |               087.txt
|   |   |               088.png
|   |   |               088.txt
|   |   |               089.png
|   |   |               089.txt
|   |   |               090.png
|   |   |               090.txt
|   |   |               091.png
|   |   |               091.txt
|   |   |               092.png
|   |   |               093.png
|   |   |               093.txt
|   |   |               094.png
|   |   |               095.png
|   |   |               095.txt
|   |   |               096.png
|   |   |               096.txt
|   |   |               097.png
|   |   |               097.txt
|   |   |               098.png
|   |   |               098.txt
|   |   |               099.png
|   |   |               099.txt
|   |   |               100.png
|   |   |               100.txt
|   |   |               101.png
|   |   |               101.txt
|   |   |               102.png
|   |   |               102.txt
|   |   |               103.png
|   |   |               104.png
|   |   |               104.txt
|   |   |               105.png
|   |   |               105.txt
|   |   |               106.png
|   |   |               106.txt
|   |   |               107.png
|   |   |               107.txt
|   |   |               108.png
|   |   |               108.txt
|   |   |               109.png
|   |   |               109.txt
|   |   |               110.png
|   |   |               110.txt
|   |   |               111.png
|   |   |               111.txt
|   |   |               112.png
|   |   |               112.txt
|   |   |               113.png
|   |   |               113.txt
|   |   |               114.png
|   |   |               114.txt
|   |   |               115.png
|   |   |               115.txt
|   |   |               116.png
|   |   |               116.txt
|   |   |               117.png
|   |   |               117.txt
|   |   |               118.png
|   |   |               118.txt
|   |   |               119.png
|   |   |               119.txt
|   |   |               120.png
|   |   |               120.txt
|   |   |               121.png
|   |   |               121.txt
|   |   |               122.png
|   |   |               122.txt
|   |   |               123.png
|   |   |               123.txt
|   |   |               124.png
|   |   |               124.txt
|   |   |               125.png
|   |   |               125.txt
|   |   |               126.png
|   |   |               126.txt
|   |   |               127.png
|   |   |               127.txt
|   |   |               128.png
|   |   |               128.txt
|   |   |               129.png
|   |   |               129.txt
|   |   |               130.png
|   |   |               130.txt
|   |   |               131.png
|   |   |               131.txt
|   |   |               132.png
|   |   |               132.txt
|   |   |               133.png
|   |   |               133.txt
|   |   |               134.png
|   |   |               134.txt
|   |   |               135.png
|   |   |               135.txt
|   |   |               136.png
|   |   |               137.png
|   |   |               137.txt
|   |   |               138.png
|   |   |               138.txt
|   |   |               139.png
|   |   |               139.txt
|   |   |               140.png
|   |   |               140.txt
|   |   |               141.png
|   |   |               141.txt
|   |   |               142.png
|   |   |               142.txt
|   |   |               143.png
|   |   |               143.txt
|   |   |               144.png
|   |   |               145.png
|   |   |               145.txt
|   |   |               146.png
|   |   |               146.txt
|   |   |               147.png
|   |   |               147.txt
|   |   |               148.png
|   |   |               148.txt
|   |   |               149.png
|   |   |               149.txt
|   |   |               150.png
|   |   |               150.txt
|   |   |               151.png
|   |   |               151.txt
|   |   |               152.png
|   |   |               152.txt
|   |   |               153.png
|   |   |               153.txt
|   |   |               154.png
|   |   |               154.txt
|   |   |               155.png
|   |   |               155.txt
|   |   |               156.png
|   |   |               156.txt
|   |   |               157.png
|   |   |               157.txt
|   |   |               158.png
|   |   |               158.txt
|   |   |               159.png
|   |   |               159.txt
|   |   |               160.png
|   |   |               160.txt
|   |   |               161.png
|   |   |               161.txt
|   |   |               162.png
|   |   |               162.txt
|   |   |               163.png
|   |   |               164.png
|   |   |               164.txt
|   |   |               165.png
|   |   |               165.txt
|   |   |               166.png
|   |   |               167.png
|   |   |               167.txt
|   |   |               168.png
|   |   |               168.txt
|   |   |               169.png
|   |   |               169.txt
|   |   |               170.png
|   |   |               170.txt
|   |   |               171.png
|   |   |               171.txt
|   |   |               172.png
|   |   |               172.txt
|   |   |               173.png
|   |   |               173.txt
|   |   |               174.png
|   |   |               174.txt
|   |   |               175.png
|   |   |               175.txt
|   |   |               176.png
|   |   |               176.txt
|   |   |               177.png
|   |   |               177.txt
|   |   |               178.png
|   |   |               178.txt
|   |   |               179.png
|   |   |               179.txt
|   |   |               180.png
|   |   |               180.txt
|   |   |               181.png
|   |   |               181.txt
|   |   |               182.png
|   |   |               182.txt
|   |   |               183.png
|   |   |               183.txt
|   |   |               184.png
|   |   |               184.txt
|   |   |               185.png
|   |   |               185.txt
|   |   |               186.png
|   |   |               186.txt
|   |   |               187.png
|   |   |               187.txt
|   |   |               188.png
|   |   |               188.txt
|   |   |               189.png
|   |   |               189.txt
|   |   |               190.png
|   |   |               190.txt
|   |   |               191.png
|   |   |               191.txt
|   |   |               192.png
|   |   |               192.txt
|   |   |               193.png
|   |   |               193.txt
|   |   |               194.png
|   |   |               194.txt
|   |   |               195.png
|   |   |               195.txt
|   |   |               196.png
|   |   |               196.txt
|   |   |               197.png
|   |   |               197.txt
|   |   |               198.png
|   |   |               198.txt
|   |   |               199.png
|   |   |               199.txt
|   |   |               200.png
|   |   |               200.txt
|   |   |               201.png
|   |   |               201.txt
|   |   |               202.png
|   |   |               202.txt
|   |   |               203.png
|   |   |               203.txt
|   |   |               204.png
|   |   |               204.txt
|   |   |               205.png
|   |   |               205.txt
|   |   |               206.png
|   |   |               206.txt
|   |   |               207.png
|   |   |               207.txt
|   |   |               208.png
|   |   |               208.txt
|   |   |               209.png
|   |   |               209.txt
|   |   |               210.png
|   |   |               210.txt
|   |   |               211.png
|   |   |               211.txt
|   |   |               212.png
|   |   |               212.txt
|   |   |               213.png
|   |   |               213.txt
|   |   |               214.png
|   |   |               214.txt
|   |   |               215.png
|   |   |               215.txt
|   |   |               216.png
|   |   |               216.txt
|   |   |               217.png
|   |   |               217.txt
|   |   |               218.png
|   |   |               218.txt
|   |   |               219.png
|   |   |               219.txt
|   |   |               220.png
|   |   |               220.txt
|   |   |               221.png
|   |   |               221.txt
|   |   |               222.png
|   |   |               222.txt
|   |   |               223.png
|   |   |               223.txt
|   |   |               224.png
|   |   |               224.txt
|   |   |               225.png
|   |   |               225.txt
|   |   |               226.png
|   |   |               226.txt
|   |   |               227.png
|   |   |               227.txt
|   |   |               228.png
|   |   |               228.txt
|   |   |               229.png
|   |   |               229.txt
|   |   |               230.png
|   |   |               230.txt
|   |   |               231.png
|   |   |               231.txt
|   |   |               232.png
|   |   |               232.txt
|   |   |               233.png
|   |   |               233.txt
|   |   |               234.png
|   |   |               234.txt
|   |   |               235.png
|   |   |               235.txt
|   |   |               236.png
|   |   |               237.png
|   |   |               237.txt
|   |   |               238.png
|   |   |               238.txt
|   |   |               239.png
|   |   |               239.txt
|   |   |               240.png
|   |   |               240.txt
|   |   |               241.png
|   |   |               241.txt
|   |   |               242.png
|   |   |               242.txt
|   |   |               243.png
|   |   |               243.txt
|   |   |               244.png
|   |   |               244.txt
|   |   |               245.png
|   |   |               246.png
|   |   |               246.txt
|   |   |               247.png
|   |   |               247.txt
|   |   |               248.png
|   |   |               248.txt
|   |   |               249.png
|   |   |               249.txt
|   |   |               250.png
|   |   |               251.png
|   |   |               251.txt
|   |   |               252.png
|   |   |               252.txt
|   |   |               253.png
|   |   |               253.txt
|   |   |               254.png
|   |   |               254.txt
|   |   |               255.png
|   |   |               255.txt
|   |   |               256.png
|   |   |               256.txt
|   |   |               257.png
|   |   |               257.txt
|   |   |               258.png
|   |   |               258.txt
|   |   |               259.png
|   |   |               259.txt
|   |   |               260.png
|   |   |               260.txt
|   |   |               261.png
|   |   |               261.txt
|   |   |               262.png
|   |   |               262.txt
|   |   |               263.png
|   |   |               263.txt
|   |   |               summary.json
|   |   |               
|   |   +---hazelnut
|   |   |   |   license.txt
|   |   |   |   normal_captions_index.json
|   |   |   |   readme.txt
|   |   |   |   
|   |   |   +---ground_truth
|   |   |   |   +---crack
|   |   |   |   |       000_mask.png
|   |   |   |   |       001_mask.png
|   |   |   |   |       002_mask.png
|   |   |   |   |       003_mask.png
|   |   |   |   |       004_mask.png
|   |   |   |   |       005_mask.png
|   |   |   |   |       006_mask.png
|   |   |   |   |       007_mask.png
|   |   |   |   |       008_mask.png
|   |   |   |   |       009_mask.png
|   |   |   |   |       010_mask.png
|   |   |   |   |       011_mask.png
|   |   |   |   |       012_mask.png
|   |   |   |   |       013_mask.png
|   |   |   |   |       014_mask.png
|   |   |   |   |       015_mask.png
|   |   |   |   |       016_mask.png
|   |   |   |   |       017_mask.png
|   |   |   |   |       
|   |   |   |   +---cut
|   |   |   |   |       000_mask.png
|   |   |   |   |       001_mask.png
|   |   |   |   |       002_mask.png
|   |   |   |   |       003_mask.png
|   |   |   |   |       004_mask.png
|   |   |   |   |       005_mask.png
|   |   |   |   |       006_mask.png
|   |   |   |   |       007_mask.png
|   |   |   |   |       008_mask.png
|   |   |   |   |       009_mask.png
|   |   |   |   |       010_mask.png
|   |   |   |   |       011_mask.png
|   |   |   |   |       012_mask.png
|   |   |   |   |       013_mask.png
|   |   |   |   |       014_mask.png
|   |   |   |   |       015_mask.png
|   |   |   |   |       016_mask.png
|   |   |   |   |       
|   |   |   |   +---hole
|   |   |   |   |       000_mask.png
|   |   |   |   |       001_mask.png
|   |   |   |   |       002_mask.png
|   |   |   |   |       003_mask.png
|   |   |   |   |       004_mask.png
|   |   |   |   |       005_mask.png
|   |   |   |   |       006_mask.png
|   |   |   |   |       007_mask.png
|   |   |   |   |       008_mask.png
|   |   |   |   |       009_mask.png
|   |   |   |   |       010_mask.png
|   |   |   |   |       011_mask.png
|   |   |   |   |       012_mask.png
|   |   |   |   |       013_mask.png
|   |   |   |   |       014_mask.png
|   |   |   |   |       015_mask.png
|   |   |   |   |       016_mask.png
|   |   |   |   |       017_mask.png
|   |   |   |   |       
|   |   |   |   \---print
|   |   |   |           000_mask.png
|   |   |   |           001_mask.png
|   |   |   |           002_mask.png
|   |   |   |           003_mask.png
|   |   |   |           004_mask.png
|   |   |   |           005_mask.png
|   |   |   |           006_mask.png
|   |   |   |           007_mask.png
|   |   |   |           008_mask.png
|   |   |   |           009_mask.png
|   |   |   |           010_mask.png
|   |   |   |           011_mask.png
|   |   |   |           012_mask.png
|   |   |   |           013_mask.png
|   |   |   |           014_mask.png
|   |   |   |           015_mask.png
|   |   |   |           016_mask.png
|   |   |   |           
|   |   |   +---test
|   |   |   |   +---crack
|   |   |   |   |       000.png
|   |   |   |   |       000.txt
|   |   |   |   |       001.png
|   |   |   |   |       001.txt
|   |   |   |   |       002.png
|   |   |   |   |       002.txt
|   |   |   |   |       003.png
|   |   |   |   |       003.txt
|   |   |   |   |       004.png
|   |   |   |   |       004.txt
|   |   |   |   |       005.png
|   |   |   |   |       005.txt
|   |   |   |   |       006.png
|   |   |   |   |       006.txt
|   |   |   |   |       007.png
|   |   |   |   |       007.txt
|   |   |   |   |       008.png
|   |   |   |   |       008.txt
|   |   |   |   |       009.png
|   |   |   |   |       009.txt
|   |   |   |   |       010.png
|   |   |   |   |       010.txt
|   |   |   |   |       011.png
|   |   |   |   |       011.txt
|   |   |   |   |       012.png
|   |   |   |   |       012.txt
|   |   |   |   |       013.png
|   |   |   |   |       013.txt
|   |   |   |   |       014.png
|   |   |   |   |       014.txt
|   |   |   |   |       015.png
|   |   |   |   |       015.txt
|   |   |   |   |       016.png
|   |   |   |   |       016.txt
|   |   |   |   |       017.png
|   |   |   |   |       017.txt
|   |   |   |   |       summary.json
|   |   |   |   |       
|   |   |   |   +---cut
|   |   |   |   |       000.png
|   |   |   |   |       000.txt
|   |   |   |   |       001.png
|   |   |   |   |       001.txt
|   |   |   |   |       002.png
|   |   |   |   |       002.txt
|   |   |   |   |       003.png
|   |   |   |   |       003.txt
|   |   |   |   |       004.png
|   |   |   |   |       004.txt
|   |   |   |   |       005.png
|   |   |   |   |       005.txt
|   |   |   |   |       006.png
|   |   |   |   |       006.txt
|   |   |   |   |       007.png
|   |   |   |   |       007.txt
|   |   |   |   |       008.png
|   |   |   |   |       008.txt
|   |   |   |   |       009.png
|   |   |   |   |       009.txt
|   |   |   |   |       010.png
|   |   |   |   |       010.txt
|   |   |   |   |       011.png
|   |   |   |   |       011.txt
|   |   |   |   |       012.png
|   |   |   |   |       012.txt
|   |   |   |   |       013.png
|   |   |   |   |       013.txt
|   |   |   |   |       014.png
|   |   |   |   |       014.txt
|   |   |   |   |       015.png
|   |   |   |   |       015.txt
|   |   |   |   |       016.png
|   |   |   |   |       016.txt
|   |   |   |   |       summary.json
|   |   |   |   |       
|   |   |   |   +---good
|   |   |   |   |       000.png
|   |   |   |   |       000.txt
|   |   |   |   |       001.png
|   |   |   |   |       001.txt
|   |   |   |   |       002.png
|   |   |   |   |       002.txt
|   |   |   |   |       003.png
|   |   |   |   |       003.txt
|   |   |   |   |       004.png
|   |   |   |   |       004.txt
|   |   |   |   |       005.png
|   |   |   |   |       005.txt
|   |   |   |   |       006.png
|   |   |   |   |       006.txt
|   |   |   |   |       007.png
|   |   |   |   |       007.txt
|   |   |   |   |       008.png
|   |   |   |   |       008.txt
|   |   |   |   |       009.png
|   |   |   |   |       009.txt
|   |   |   |   |       010.png
|   |   |   |   |       010.txt
|   |   |   |   |       011.png
|   |   |   |   |       011.txt
|   |   |   |   |       012.png
|   |   |   |   |       012.txt
|   |   |   |   |       013.png
|   |   |   |   |       013.txt
|   |   |   |   |       014.png
|   |   |   |   |       014.txt
|   |   |   |   |       015.png
|   |   |   |   |       015.txt
|   |   |   |   |       016.png
|   |   |   |   |       016.txt
|   |   |   |   |       017.png
|   |   |   |   |       017.txt
|   |   |   |   |       018.png
|   |   |   |   |       018.txt
|   |   |   |   |       019.png
|   |   |   |   |       019.txt
|   |   |   |   |       020.png
|   |   |   |   |       020.txt
|   |   |   |   |       021.png
|   |   |   |   |       021.txt
|   |   |   |   |       022.png
|   |   |   |   |       022.txt
|   |   |   |   |       023.png
|   |   |   |   |       023.txt
|   |   |   |   |       024.png
|   |   |   |   |       024.txt
|   |   |   |   |       025.png
|   |   |   |   |       025.txt
|   |   |   |   |       026.png
|   |   |   |   |       026.txt
|   |   |   |   |       027.png
|   |   |   |   |       027.txt
|   |   |   |   |       028.png
|   |   |   |   |       028.txt
|   |   |   |   |       029.png
|   |   |   |   |       029.txt
|   |   |   |   |       030.png
|   |   |   |   |       030.txt
|   |   |   |   |       031.png
|   |   |   |   |       031.txt
|   |   |   |   |       032.png
|   |   |   |   |       032.txt
|   |   |   |   |       033.png
|   |   |   |   |       033.txt
|   |   |   |   |       034.png
|   |   |   |   |       034.txt
|   |   |   |   |       035.png
|   |   |   |   |       035.txt
|   |   |   |   |       036.png
|   |   |   |   |       036.txt
|   |   |   |   |       037.png
|   |   |   |   |       037.txt
|   |   |   |   |       038.png
|   |   |   |   |       038.txt
|   |   |   |   |       039.png
|   |   |   |   |       039.txt
|   |   |   |   |       summary.json
|   |   |   |   |       
|   |   |   |   +---hole
|   |   |   |   |       000.png
|   |   |   |   |       000.txt
|   |   |   |   |       001.png
|   |   |   |   |       001.txt
|   |   |   |   |       002.png
|   |   |   |   |       002.txt
|   |   |   |   |       003.png
|   |   |   |   |       003.txt
|   |   |   |   |       004.png
|   |   |   |   |       004.txt
|   |   |   |   |       005.png
|   |   |   |   |       005.txt
|   |   |   |   |       006.png
|   |   |   |   |       006.txt
|   |   |   |   |       007.png
|   |   |   |   |       007.txt
|   |   |   |   |       008.png
|   |   |   |   |       008.txt
|   |   |   |   |       009.png
|   |   |   |   |       009.txt
|   |   |   |   |       010.png
|   |   |   |   |       010.txt
|   |   |   |   |       011.png
|   |   |   |   |       011.txt
|   |   |   |   |       012.png
|   |   |   |   |       012.txt
|   |   |   |   |       013.png
|   |   |   |   |       013.txt
|   |   |   |   |       014.png
|   |   |   |   |       014.txt
|   |   |   |   |       015.png
|   |   |   |   |       015.txt
|   |   |   |   |       016.png
|   |   |   |   |       016.txt
|   |   |   |   |       017.png
|   |   |   |   |       017.txt
|   |   |   |   |       summary.json
|   |   |   |   |       
|   |   |   |   \---print
|   |   |   |           000.png
|   |   |   |           000.txt
|   |   |   |           001.png
|   |   |   |           001.txt
|   |   |   |           002.png
|   |   |   |           002.txt
|   |   |   |           003.png
|   |   |   |           003.txt
|   |   |   |           004.png
|   |   |   |           004.txt
|   |   |   |           005.png
|   |   |   |           005.txt
|   |   |   |           006.png
|   |   |   |           006.txt
|   |   |   |           007.png
|   |   |   |           007.txt
|   |   |   |           008.png
|   |   |   |           008.txt
|   |   |   |           009.png
|   |   |   |           009.txt
|   |   |   |           010.png
|   |   |   |           010.txt
|   |   |   |           011.png
|   |   |   |           011.txt
|   |   |   |           012.png
|   |   |   |           012.txt
|   |   |   |           013.png
|   |   |   |           013.txt
|   |   |   |           014.png
|   |   |   |           014.txt
|   |   |   |           015.png
|   |   |   |           015.txt
|   |   |   |           016.png
|   |   |   |           016.txt
|   |   |   |           summary.json
|   |   |   |           
|   |   |   \---train
|   |   |       \---good
|   |   |               000.png
|   |   |               000.txt
|   |   |               001.png
|   |   |               001.txt
|   |   |               002.png
|   |   |               002.txt
|   |   |               003.png
|   |   |               003.txt
|   |   |               004.png
|   |   |               004.txt
|   |   |               005.png
|   |   |               005.txt
|   |   |               006.png
|   |   |               006.txt
|   |   |               007.png
|   |   |               007.txt
|   |   |               008.png
|   |   |               008.txt
|   |   |               009.png
|   |   |               009.txt
|   |   |               010.png
|   |   |               010.txt
|   |   |               011.png
|   |   |               011.txt
|   |   |               012.png
|   |   |               012.txt
|   |   |               013.png
|   |   |               013.txt
|   |   |               014.png
|   |   |               014.txt
|   |   |               015.png
|   |   |               015.txt
|   |   |               016.png
|   |   |               016.txt
|   |   |               017.png
|   |   |               017.txt
|   |   |               018.png
|   |   |               018.txt
|   |   |               019.png
|   |   |               019.txt
|   |   |               020.png
|   |   |               020.txt
|   |   |               021.png
|   |   |               021.txt
|   |   |               022.png
|   |   |               022.txt
|   |   |               023.png
|   |   |               023.txt
|   |   |               024.png
|   |   |               024.txt
|   |   |               025.png
|   |   |               025.txt
|   |   |               026.png
|   |   |               026.txt
|   |   |               027.png
|   |   |               027.txt
|   |   |               028.png
|   |   |               028.txt
|   |   |               029.png
|   |   |               029.txt
|   |   |               030.png
|   |   |               030.txt
|   |   |               031.png
|   |   |               031.txt
|   |   |               032.png
|   |   |               032.txt
|   |   |               033.png
|   |   |               033.txt
|   |   |               034.png
|   |   |               034.txt
|   |   |               035.png
|   |   |               035.txt
|   |   |               036.png
|   |   |               036.txt
|   |   |               037.png
|   |   |               037.txt
|   |   |               038.png
|   |   |               038.txt
|   |   |               039.png
|   |   |               039.txt
|   |   |               040.png
|   |   |               040.txt
|   |   |               041.png
|   |   |               041.txt
|   |   |               042.png
|   |   |               042.txt
|   |   |               043.png
|   |   |               043.txt
|   |   |               044.png
|   |   |               044.txt
|   |   |               045.png
|   |   |               045.txt
|   |   |               046.png
|   |   |               046.txt
|   |   |               047.png
|   |   |               047.txt
|   |   |               048.png
|   |   |               048.txt
|   |   |               049.png
|   |   |               049.txt
|   |   |               050.png
|   |   |               050.txt
|   |   |               051.png
|   |   |               051.txt
|   |   |               052.png
|   |   |               052.txt
|   |   |               053.png
|   |   |               053.txt
|   |   |               054.png
|   |   |               054.txt
|   |   |               055.png
|   |   |               055.txt
|   |   |               056.png
|   |   |               056.txt
|   |   |               057.png
|   |   |               057.txt
|   |   |               058.png
|   |   |               058.txt
|   |   |               059.png
|   |   |               059.txt
|   |   |               060.png
|   |   |               060.txt
|   |   |               061.png
|   |   |               061.txt
|   |   |               062.png
|   |   |               062.txt
|   |   |               063.png
|   |   |               063.txt
|   |   |               064.png
|   |   |               064.txt
|   |   |               065.png
|   |   |               065.txt
|   |   |               066.png
|   |   |               066.txt
|   |   |               067.png
|   |   |               067.txt
|   |   |               068.png
|   |   |               068.txt
|   |   |               069.png
|   |   |               069.txt
|   |   |               070.png
|   |   |               070.txt
|   |   |               071.png
|   |   |               071.txt
|   |   |               072.png
|   |   |               072.txt
|   |   |               073.png
|   |   |               073.txt
|   |   |               074.png
|   |   |               074.txt
|   |   |               075.png
|   |   |               075.txt
|   |   |               076.png
|   |   |               076.txt
|   |   |               077.png
|   |   |               077.txt
|   |   |               078.png
|   |   |               078.txt
|   |   |               079.png
|   |   |               079.txt
|   |   |               080.png
|   |   |               080.txt
|   |   |               081.png
|   |   |               081.txt
|   |   |               082.png
|   |   |               082.txt
|   |   |               083.png
|   |   |               083.txt
|   |   |               084.png
|   |   |               084.txt
|   |   |               085.png
|   |   |               085.txt
|   |   |               086.png
|   |   |               086.txt
|   |   |               087.png
|   |   |               087.txt
|   |   |               088.png
|   |   |               088.txt
|   |   |               089.png
|   |   |               089.txt
|   |   |               090.png
|   |   |               090.txt
|   |   |               091.png
|   |   |               091.txt
|   |   |               092.png
|   |   |               092.txt
|   |   |               093.png
|   |   |               093.txt
|   |   |               094.png
|   |   |               094.txt
|   |   |               095.png
|   |   |               095.txt
|   |   |               096.png
|   |   |               096.txt
|   |   |               097.png
|   |   |               097.txt
|   |   |               098.png
|   |   |               098.txt
|   |   |               099.png
|   |   |               099.txt
|   |   |               100.png
|   |   |               100.txt
|   |   |               101.png
|   |   |               101.txt
|   |   |               102.png
|   |   |               102.txt
|   |   |               103.png
|   |   |               103.txt
|   |   |               104.png
|   |   |               104.txt
|   |   |               105.png
|   |   |               105.txt
|   |   |               106.png
|   |   |               106.txt
|   |   |               107.png
|   |   |               107.txt
|   |   |               108.png
|   |   |               108.txt
|   |   |               109.png
|   |   |               109.txt
|   |   |               110.png
|   |   |               110.txt
|   |   |               111.png
|   |   |               111.txt
|   |   |               112.png
|   |   |               112.txt
|   |   |               113.png
|   |   |               113.txt
|   |   |               114.png
|   |   |               114.txt
|   |   |               115.png
|   |   |               115.txt
|   |   |               116.png
|   |   |               116.txt
|   |   |               117.png
|   |   |               117.txt
|   |   |               118.png
|   |   |               118.txt
|   |   |               119.png
|   |   |               119.txt
|   |   |               120.png
|   |   |               120.txt
|   |   |               121.png
|   |   |               121.txt
|   |   |               122.png
|   |   |               122.txt
|   |   |               123.png
|   |   |               123.txt
|   |   |               124.png
|   |   |               124.txt
|   |   |               125.png
|   |   |               125.txt
|   |   |               126.png
|   |   |               126.txt
|   |   |               127.png
|   |   |               127.txt
|   |   |               128.png
|   |   |               128.txt
|   |   |               129.png
|   |   |               129.txt
|   |   |               130.png
|   |   |               130.txt
|   |   |               131.png
|   |   |               131.txt
|   |   |               132.png
|   |   |               132.txt
|   |   |               133.png
|   |   |               133.txt
|   |   |               134.png
|   |   |               134.txt
|   |   |               135.png
|   |   |               135.txt
|   |   |               136.png
|   |   |               136.txt
|   |   |               137.png
|   |   |               137.txt
|   |   |               138.png
|   |   |               138.txt
|   |   |               139.png
|   |   |               139.txt
|   |   |               140.png
|   |   |               140.txt
|   |   |               141.png
|   |   |               141.txt
|   |   |               142.png
|   |   |               142.txt
|   |   |               143.png
|   |   |               143.txt
|   |   |               144.png
|   |   |               144.txt
|   |   |               145.png
|   |   |               145.txt
|   |   |               146.png
|   |   |               146.txt
|   |   |               147.png
|   |   |               147.txt
|   |   |               148.png
|   |   |               148.txt
|   |   |               149.png
|   |   |               149.txt
|   |   |               150.png
|   |   |               150.txt
|   |   |               151.png
|   |   |               151.txt
|   |   |               152.png
|   |   |               152.txt
|   |   |               153.png
|   |   |               153.txt
|   |   |               154.png
|   |   |               154.txt
|   |   |               155.png
|   |   |               155.txt
|   |   |               156.png
|   |   |               156.txt
|   |   |               157.png
|   |   |               157.txt
|   |   |               158.png
|   |   |               158.txt
|   |   |               159.png
|   |   |               159.txt
|   |   |               160.png
|   |   |               160.txt
|   |   |               161.png
|   |   |               161.txt
|   |   |               162.png
|   |   |               162.txt
|   |   |               163.png
|   |   |               163.txt
|   |   |               164.png
|   |   |               164.txt
|   |   |               165.png
|   |   |               165.txt
|   |   |               166.png
|   |   |               166.txt
|   |   |               167.png
|   |   |               167.txt
|   |   |               168.png
|   |   |               168.txt
|   |   |               169.png
|   |   |               169.txt
|   |   |               170.png
|   |   |               170.txt
|   |   |               171.png
|   |   |               171.txt
|   |   |               172.png
|   |   |               172.txt
|   |   |               173.png
|   |   |               173.txt
|   |   |               174.png
|   |   |               174.txt
|   |   |               175.png
|   |   |               175.txt
|   |   |               176.png
|   |   |               176.txt
|   |   |               177.png
|   |   |               177.txt
|   |   |               178.png
|   |   |               178.txt
|   |   |               179.png
|   |   |               179.txt
|   |   |               180.png
|   |   |               180.txt
|   |   |               181.png
|   |   |               181.txt
|   |   |               182.png
|   |   |               182.txt
|   |   |               183.png
|   |   |               183.txt
|   |   |               184.png
|   |   |               184.txt
|   |   |               185.png
|   |   |               185.txt
|   |   |               186.png
|   |   |               186.txt
|   |   |               187.png
|   |   |               187.txt
|   |   |               188.png
|   |   |               188.txt
|   |   |               189.png
|   |   |               189.txt
|   |   |               190.png
|   |   |               190.txt
|   |   |               191.png
|   |   |               191.txt
|   |   |               192.png
|   |   |               192.txt
|   |   |               193.png
|   |   |               193.txt
|   |   |               194.png
|   |   |               194.txt
|   |   |               195.png
|   |   |               195.txt
|   |   |               196.png
|   |   |               196.txt
|   |   |               197.png
|   |   |               197.txt
|   |   |               198.png
|   |   |               198.txt
|   |   |               199.png
|   |   |               199.txt
|   |   |               200.png
|   |   |               200.txt
|   |   |               201.png
|   |   |               201.txt
|   |   |               202.png
|   |   |               202.txt
|   |   |               203.png
|   |   |               203.txt
|   |   |               204.png
|   |   |               204.txt
|   |   |               205.png
|   |   |               205.txt
|   |   |               206.png
|   |   |               206.txt
|   |   |               207.png
|   |   |               207.txt
|   |   |               208.png
|   |   |               208.txt
|   |   |               209.png
|   |   |               209.txt
|   |   |               210.png
|   |   |               210.txt
|   |   |               211.png
|   |   |               211.txt
|   |   |               212.png
|   |   |               212.txt
|   |   |               213.png
|   |   |               213.txt
|   |   |               214.png
|   |   |               214.txt
|   |   |               215.png
|   |   |               215.txt
|   |   |               216.png
|   |   |               216.txt
|   |   |               217.png
|   |   |               217.txt
|   |   |               218.png
|   |   |               218.txt
|   |   |               219.png
|   |   |               219.txt
|   |   |               220.png
|   |   |               220.txt
|   |   |               221.png
|   |   |               221.txt
|   |   |               222.png
|   |   |               222.txt
|   |   |               223.png
|   |   |               223.txt
|   |   |               224.png
|   |   |               224.txt
|   |   |               225.png
|   |   |               225.txt
|   |   |               226.png
|   |   |               226.txt
|   |   |               227.png
|   |   |               227.txt
|   |   |               228.png
|   |   |               228.txt
|   |   |               229.png
|   |   |               229.txt
|   |   |               230.png
|   |   |               230.txt
|   |   |               231.png
|   |   |               231.txt
|   |   |               232.png
|   |   |               232.txt
|   |   |               233.png
|   |   |               233.txt
|   |   |               234.png
|   |   |               234.txt
|   |   |               235.png
|   |   |               235.txt
|   |   |               236.png
|   |   |               236.txt
|   |   |               237.png
|   |   |               237.txt
|   |   |               238.png
|   |   |               238.txt
|   |   |               239.png
|   |   |               239.txt
|   |   |               240.png
|   |   |               240.txt
|   |   |               241.png
|   |   |               241.txt
|   |   |               242.png
|   |   |               242.txt
|   |   |               243.png
|   |   |               243.txt
|   |   |               244.png
|   |   |               244.txt
|   |   |               245.png
|   |   |               245.txt
|   |   |               246.png
|   |   |               246.txt
|   |   |               247.png
|   |   |               247.txt
|   |   |               248.png
|   |   |               248.txt
|   |   |               249.png
|   |   |               249.txt
|   |   |               250.png
|   |   |               250.txt
|   |   |               251.png
|   |   |               251.txt
|   |   |               252.png
|   |   |               252.txt
|   |   |               253.png
|   |   |               253.txt
|   |   |               254.png
|   |   |               254.txt
|   |   |               255.png
|   |   |               255.txt
|   |   |               256.png
|   |   |               256.txt
|   |   |               257.png
|   |   |               257.txt
|   |   |               258.png
|   |   |               258.txt
|   |   |               259.png
|   |   |               259.txt
|   |   |               260.png
|   |   |               260.txt
|   |   |               261.png
|   |   |               261.txt
|   |   |               262.png
|   |   |               262.txt
|   |   |               263.png
|   |   |               263.txt
|   |   |               264.png
|   |   |               264.txt
|   |   |               265.png
|   |   |               265.txt
|   |   |               266.png
|   |   |               266.txt
|   |   |               267.png
|   |   |               267.txt
|   |   |               268.png
|   |   |               268.txt
|   |   |               269.png
|   |   |               269.txt
|   |   |               270.png
|   |   |               270.txt
|   |   |               271.png
|   |   |               271.txt
|   |   |               272.png
|   |   |               272.txt
|   |   |               273.png
|   |   |               273.txt
|   |   |               274.png
|   |   |               274.txt
|   |   |               275.png
|   |   |               275.txt
|   |   |               276.png
|   |   |               276.txt
|   |   |               277.png
|   |   |               277.txt
|   |   |               278.png
|   |   |               278.txt
|   |   |               279.png
|   |   |               279.txt
|   |   |               280.png
|   |   |               280.txt
|   |   |               281.png
|   |   |               281.txt
|   |   |               282.png
|   |   |               282.txt
|   |   |               283.png
|   |   |               283.txt
|   |   |               284.png
|   |   |               284.txt
|   |   |               285.png
|   |   |               285.txt
|   |   |               286.png
|   |   |               286.txt
|   |   |               287.png
|   |   |               287.txt
|   |   |               288.png
|   |   |               288.txt
|   |   |               289.png
|   |   |               289.txt
|   |   |               290.png
|   |   |               290.txt
|   |   |               291.png
|   |   |               291.txt
|   |   |               292.png
|   |   |               292.txt
|   |   |               293.png
|   |   |               293.txt
|   |   |               294.png
|   |   |               294.txt
|   |   |               295.png
|   |   |               295.txt
|   |   |               296.png
|   |   |               296.txt
|   |   |               297.png
|   |   |               297.txt
|   |   |               298.png
|   |   |               298.txt
|   |   |               299.png
|   |   |               299.txt
|   |   |               300.png
|   |   |               300.txt
|   |   |               301.png
|   |   |               301.txt
|   |   |               302.png
|   |   |               302.txt
|   |   |               303.png
|   |   |               303.txt
|   |   |               304.png
|   |   |               304.txt
|   |   |               305.png
|   |   |               305.txt
|   |   |               306.png
|   |   |               306.txt
|   |   |               307.png
|   |   |               307.txt
|   |   |               308.png
|   |   |               308.txt
|   |   |               309.png
|   |   |               309.txt
|   |   |               310.png
|   |   |               310.txt
|   |   |               311.png
|   |   |               311.txt
|   |   |               312.png
|   |   |               312.txt
|   |   |               313.png
|   |   |               313.txt
|   |   |               314.png
|   |   |               314.txt
|   |   |               315.png
|   |   |               315.txt
|   |   |               316.png
|   |   |               316.txt
|   |   |               317.png
|   |   |               317.txt
|   |   |               318.png
|   |   |               318.txt
|   |   |               319.png
|   |   |               319.txt
|   |   |               320.png
|   |   |               320.txt
|   |   |               321.png
|   |   |               321.txt
|   |   |               322.png
|   |   |               322.txt
|   |   |               323.png
|   |   |               323.txt
|   |   |               324.png
|   |   |               324.txt
|   |   |               325.png
|   |   |               325.txt
|   |   |               326.png
|   |   |               326.txt
|   |   |               327.png
|   |   |               327.txt
|   |   |               328.png
|   |   |               328.txt
|   |   |               329.png
|   |   |               329.txt
|   |   |               330.png
|   |   |               330.txt
|   |   |               331.png
|   |   |               331.txt
|   |   |               332.png
|   |   |               332.txt
|   |   |               333.png
|   |   |               333.txt
|   |   |               334.png
|   |   |               334.txt
|   |   |               335.png
|   |   |               335.txt
|   |   |               336.png
|   |   |               336.txt
|   |   |               337.png
|   |   |               337.txt
|   |   |               338.png
|   |   |               338.txt
|   |   |               339.png
|   |   |               339.txt
|   |   |               340.png
|   |   |               340.txt
|   |   |               341.png
|   |   |               341.txt
|   |   |               342.png
|   |   |               342.txt
|   |   |               343.png
|   |   |               343.txt
|   |   |               344.png
|   |   |               344.txt
|   |   |               345.png
|   |   |               345.txt
|   |   |               346.png
|   |   |               346.txt
|   |   |               347.png
|   |   |               347.txt
|   |   |               348.png
|   |   |               348.txt
|   |   |               349.png
|   |   |               349.txt
|   |   |               350.png
|   |   |               350.txt
|   |   |               351.png
|   |   |               351.txt
|   |   |               352.png
|   |   |               352.txt
|   |   |               353.png
|   |   |               353.txt
|   |   |               354.png
|   |   |               354.txt
|   |   |               355.png
|   |   |               355.txt
|   |   |               356.png
|   |   |               356.txt
|   |   |               357.png
|   |   |               357.txt
|   |   |               358.png
|   |   |               358.txt
|   |   |               359.png
|   |   |               359.txt
|   |   |               360.png
|   |   |               360.txt
|   |   |               361.png
|   |   |               361.txt
|   |   |               362.png
|   |   |               362.txt
|   |   |               363.png
|   |   |               363.txt
|   |   |               364.png
|   |   |               364.txt
|   |   |               365.png
|   |   |               365.txt
|   |   |               366.png
|   |   |               366.txt
|   |   |               367.png
|   |   |               367.txt
|   |   |               368.png
|   |   |               368.txt
|   |   |               369.png
|   |   |               369.txt
|   |   |               370.png
|   |   |               370.txt
|   |   |               371.png
|   |   |               371.txt
|   |   |               372.png
|   |   |               372.txt
|   |   |               373.png
|   |   |               373.txt
|   |   |               374.png
|   |   |               374.txt
|   |   |               375.png
|   |   |               375.txt
|   |   |               376.png
|   |   |               376.txt
|   |   |               377.png
|   |   |               377.txt
|   |   |               378.png
|   |   |               378.txt
|   |   |               379.png
|   |   |               379.txt
|   |   |               380.png
|   |   |               380.txt
|   |   |               381.png
|   |   |               381.txt
|   |   |               382.png
|   |   |               382.txt
|   |   |               383.png
|   |   |               383.txt
|   |   |               384.png
|   |   |               384.txt
|   |   |               385.png
|   |   |               385.txt
|   |   |               386.png
|   |   |               386.txt
|   |   |               387.png
|   |   |               387.txt
|   |   |               388.png
|   |   |               388.txt
|   |   |               389.png
|   |   |               389.txt
|   |   |               390.png
|   |   |               390.txt
|   |   |               summary.json
|   |   |               
|   |   +---leather
|   |   |   |   license.txt
|   |   |   |   normal_captions_index.json
|   |   |   |   readme.txt
|   |   |   |   
|   |   |   +---ground_truth
|   |   |   |   +---color
|   |   |   |   |       000_mask.png
|   |   |   |   |       001_mask.png
|   |   |   |   |       002_mask.png
|   |   |   |   |       003_mask.png
|   |   |   |   |       004_mask.png
|   |   |   |   |       005_mask.png
|   |   |   |   |       006_mask.png
|   |   |   |   |       007_mask.png
|   |   |   |   |       008_mask.png
|   |   |   |   |       009_mask.png
|   |   |   |   |       010_mask.png
|   |   |   |   |       011_mask.png
|   |   |   |   |       012_mask.png
|   |   |   |   |       013_mask.png
|   |   |   |   |       014_mask.png
|   |   |   |   |       015_mask.png
|   |   |   |   |       016_mask.png
|   |   |   |   |       017_mask.png
|   |   |   |   |       018_mask.png
|   |   |   |   |       
|   |   |   |   +---cut
|   |   |   |   |       000_mask.png
|   |   |   |   |       001_mask.png
|   |   |   |   |       002_mask.png
|   |   |   |   |       003_mask.png
|   |   |   |   |       004_mask.png
|   |   |   |   |       005_mask.png
|   |   |   |   |       006_mask.png
|   |   |   |   |       007_mask.png
|   |   |   |   |       008_mask.png
|   |   |   |   |       009_mask.png
|   |   |   |   |       010_mask.png
|   |   |   |   |       011_mask.png
|   |   |   |   |       012_mask.png
|   |   |   |   |       013_mask.png
|   |   |   |   |       014_mask.png
|   |   |   |   |       015_mask.png
|   |   |   |   |       016_mask.png
|   |   |   |   |       017_mask.png
|   |   |   |   |       018_mask.png
|   |   |   |   |       
|   |   |   |   +---fold
|   |   |   |   |       000_mask.png
|   |   |   |   |       001_mask.png
|   |   |   |   |       002_mask.png
|   |   |   |   |       003_mask.png
|   |   |   |   |       004_mask.png
|   |   |   |   |       005_mask.png
|   |   |   |   |       006_mask.png
|   |   |   |   |       007_mask.png
|   |   |   |   |       008_mask.png
|   |   |   |   |       009_mask.png
|   |   |   |   |       010_mask.png
|   |   |   |   |       011_mask.png
|   |   |   |   |       012_mask.png
|   |   |   |   |       013_mask.png
|   |   |   |   |       014_mask.png
|   |   |   |   |       015_mask.png
|   |   |   |   |       016_mask.png
|   |   |   |   |       
|   |   |   |   +---glue
|   |   |   |   |       000_mask.png
|   |   |   |   |       001_mask.png
|   |   |   |   |       002_mask.png
|   |   |   |   |       003_mask.png
|   |   |   |   |       004_mask.png
|   |   |   |   |       005_mask.png
|   |   |   |   |       006_mask.png
|   |   |   |   |       007_mask.png
|   |   |   |   |       008_mask.png
|   |   |   |   |       009_mask.png
|   |   |   |   |       010_mask.png
|   |   |   |   |       011_mask.png
|   |   |   |   |       012_mask.png
|   |   |   |   |       013_mask.png
|   |   |   |   |       014_mask.png
|   |   |   |   |       015_mask.png
|   |   |   |   |       016_mask.png
|   |   |   |   |       017_mask.png
|   |   |   |   |       018_mask.png
|   |   |   |   |       
|   |   |   |   \---poke
|   |   |   |           000_mask.png
|   |   |   |           001_mask.png
|   |   |   |           002_mask.png
|   |   |   |           003_mask.png
|   |   |   |           004_mask.png
|   |   |   |           005_mask.png
|   |   |   |           006_mask.png
|   |   |   |           007_mask.png
|   |   |   |           008_mask.png
|   |   |   |           009_mask.png
|   |   |   |           010_mask.png
|   |   |   |           011_mask.png
|   |   |   |           012_mask.png
|   |   |   |           013_mask.png
|   |   |   |           014_mask.png
|   |   |   |           015_mask.png
|   |   |   |           016_mask.png
|   |   |   |           017_mask.png
|   |   |   |           
|   |   |   +---test
|   |   |   |   +---color
|   |   |   |   |       000.png
|   |   |   |   |       000.txt
|   |   |   |   |       001.png
|   |   |   |   |       001.txt
|   |   |   |   |       002.png
|   |   |   |   |       002.txt
|   |   |   |   |       003.png
|   |   |   |   |       003.txt
|   |   |   |   |       004.png
|   |   |   |   |       004.txt
|   |   |   |   |       005.png
|   |   |   |   |       005.txt
|   |   |   |   |       006.png
|   |   |   |   |       006.txt
|   |   |   |   |       007.png
|   |   |   |   |       007.txt
|   |   |   |   |       008.png
|   |   |   |   |       008.txt
|   |   |   |   |       009.png
|   |   |   |   |       009.txt
|   |   |   |   |       010.png
|   |   |   |   |       010.txt
|   |   |   |   |       011.png
|   |   |   |   |       011.txt
|   |   |   |   |       012.png
|   |   |   |   |       012.txt
|   |   |   |   |       013.png
|   |   |   |   |       013.txt
|   |   |   |   |       014.png
|   |   |   |   |       014.txt
|   |   |   |   |       015.png
|   |   |   |   |       015.txt
|   |   |   |   |       016.png
|   |   |   |   |       016.txt
|   |   |   |   |       017.png
|   |   |   |   |       017.txt
|   |   |   |   |       018.png
|   |   |   |   |       018.txt
|   |   |   |   |       summary.json
|   |   |   |   |       
|   |   |   |   +---cut
|   |   |   |   |       000.png
|   |   |   |   |       000.txt
|   |   |   |   |       001.png
|   |   |   |   |       001.txt
|   |   |   |   |       002.png
|   |   |   |   |       002.txt
|   |   |   |   |       003.png
|   |   |   |   |       003.txt
|   |   |   |   |       004.png
|   |   |   |   |       004.txt
|   |   |   |   |       005.png
|   |   |   |   |       005.txt
|   |   |   |   |       006.png
|   |   |   |   |       006.txt
|   |   |   |   |       007.png
|   |   |   |   |       007.txt
|   |   |   |   |       008.png
|   |   |   |   |       008.txt
|   |   |   |   |       009.png
|   |   |   |   |       009.txt
|   |   |   |   |       010.png
|   |   |   |   |       010.txt
|   |   |   |   |       011.png
|   |   |   |   |       011.txt
|   |   |   |   |       012.png
|   |   |   |   |       012.txt
|   |   |   |   |       013.png
|   |   |   |   |       013.txt
|   |   |   |   |       014.png
|   |   |   |   |       014.txt
|   |   |   |   |       015.png
|   |   |   |   |       015.txt
|   |   |   |   |       016.png
|   |   |   |   |       016.txt
|   |   |   |   |       017.png
|   |   |   |   |       017.txt
|   |   |   |   |       018.png
|   |   |   |   |       018.txt
|   |   |   |   |       summary.json
|   |   |   |   |       
|   |   |   |   +---fold
|   |   |   |   |       000.png
|   |   |   |   |       000.txt
|   |   |   |   |       001.png
|   |   |   |   |       001.txt
|   |   |   |   |       002.png
|   |   |   |   |       002.txt
|   |   |   |   |       003.png
|   |   |   |   |       003.txt
|   |   |   |   |       004.png
|   |   |   |   |       004.txt
|   |   |   |   |       005.png
|   |   |   |   |       005.txt
|   |   |   |   |       006.png
|   |   |   |   |       006.txt
|   |   |   |   |       007.png
|   |   |   |   |       007.txt
|   |   |   |   |       008.png
|   |   |   |   |       008.txt
|   |   |   |   |       009.png
|   |   |   |   |       009.txt
|   |   |   |   |       010.png
|   |   |   |   |       010.txt
|   |   |   |   |       011.png
|   |   |   |   |       011.txt
|   |   |   |   |       012.png
|   |   |   |   |       012.txt
|   |   |   |   |       013.png
|   |   |   |   |       013.txt
|   |   |   |   |       014.png
|   |   |   |   |       014.txt
|   |   |   |   |       015.png
|   |   |   |   |       015.txt
|   |   |   |   |       016.png
|   |   |   |   |       016.txt
|   |   |   |   |       summary.json
|   |   |   |   |       
|   |   |   |   +---glue
|   |   |   |   |       000.png
|   |   |   |   |       000.txt
|   |   |   |   |       001.png
|   |   |   |   |       001.txt
|   |   |   |   |       002.png
|   |   |   |   |       002.txt
|   |   |   |   |       003.png
|   |   |   |   |       003.txt
|   |   |   |   |       004.png
|   |   |   |   |       004.txt
|   |   |   |   |       005.png
|   |   |   |   |       005.txt
|   |   |   |   |       006.png
|   |   |   |   |       006.txt
|   |   |   |   |       007.png
|   |   |   |   |       007.txt
|   |   |   |   |       008.png
|   |   |   |   |       008.txt
|   |   |   |   |       009.png
|   |   |   |   |       009.txt
|   |   |   |   |       010.png
|   |   |   |   |       010.txt
|   |   |   |   |       011.png
|   |   |   |   |       011.txt
|   |   |   |   |       012.png
|   |   |   |   |       012.txt
|   |   |   |   |       013.png
|   |   |   |   |       013.txt
|   |   |   |   |       014.png
|   |   |   |   |       014.txt
|   |   |   |   |       015.png
|   |   |   |   |       015.txt
|   |   |   |   |       016.png
|   |   |   |   |       016.txt
|   |   |   |   |       017.png
|   |   |   |   |       017.txt
|   |   |   |   |       018.png
|   |   |   |   |       018.txt
|   |   |   |   |       summary.json
|   |   |   |   |       
|   |   |   |   +---good
|   |   |   |   |       000.png
|   |   |   |   |       000.txt
|   |   |   |   |       001.png
|   |   |   |   |       001.txt
|   |   |   |   |       002.png
|   |   |   |   |       002.txt
|   |   |   |   |       003.png
|   |   |   |   |       003.txt
|   |   |   |   |       004.png
|   |   |   |   |       004.txt
|   |   |   |   |       005.png
|   |   |   |   |       005.txt
|   |   |   |   |       006.png
|   |   |   |   |       006.txt
|   |   |   |   |       007.png
|   |   |   |   |       007.txt
|   |   |   |   |       008.png
|   |   |   |   |       008.txt
|   |   |   |   |       009.png
|   |   |   |   |       009.txt
|   |   |   |   |       010.png
|   |   |   |   |       010.txt
|   |   |   |   |       011.png
|   |   |   |   |       011.txt
|   |   |   |   |       012.png
|   |   |   |   |       012.txt
|   |   |   |   |       013.png
|   |   |   |   |       013.txt
|   |   |   |   |       014.png
|   |   |   |   |       014.txt
|   |   |   |   |       015.png
|   |   |   |   |       015.txt
|   |   |   |   |       016.png
|   |   |   |   |       016.txt
|   |   |   |   |       017.png
|   |   |   |   |       017.txt
|   |   |   |   |       018.png
|   |   |   |   |       018.txt
|   |   |   |   |       019.png
|   |   |   |   |       019.txt
|   |   |   |   |       020.png
|   |   |   |   |       020.txt
|   |   |   |   |       021.png
|   |   |   |   |       021.txt
|   |   |   |   |       022.png
|   |   |   |   |       022.txt
|   |   |   |   |       023.png
|   |   |   |   |       023.txt
|   |   |   |   |       024.png
|   |   |   |   |       024.txt
|   |   |   |   |       025.png
|   |   |   |   |       025.txt
|   |   |   |   |       026.png
|   |   |   |   |       026.txt
|   |   |   |   |       027.png
|   |   |   |   |       027.txt
|   |   |   |   |       028.png
|   |   |   |   |       028.txt
|   |   |   |   |       029.png
|   |   |   |   |       029.txt
|   |   |   |   |       030.png
|   |   |   |   |       030.txt
|   |   |   |   |       031.png
|   |   |   |   |       031.txt
|   |   |   |   |       summary.json
|   |   |   |   |       
|   |   |   |   \---poke
|   |   |   |           000.png
|   |   |   |           000.txt
|   |   |   |           001.png
|   |   |   |           001.txt
|   |   |   |           002.png
|   |   |   |           002.txt
|   |   |   |           003.png
|   |   |   |           003.txt
|   |   |   |           004.png
|   |   |   |           004.txt
|   |   |   |           005.png
|   |   |   |           005.txt
|   |   |   |           006.png
|   |   |   |           006.txt
|   |   |   |           007.png
|   |   |   |           007.txt
|   |   |   |           008.png
|   |   |   |           008.txt
|   |   |   |           009.png
|   |   |   |           009.txt
|   |   |   |           010.png
|   |   |   |           010.txt
|   |   |   |           011.png
|   |   |   |           011.txt
|   |   |   |           012.png
|   |   |   |           012.txt
|   |   |   |           013.png
|   |   |   |           013.txt
|   |   |   |           014.png
|   |   |   |           014.txt
|   |   |   |           015.png
|   |   |   |           015.txt
|   |   |   |           016.png
|   |   |   |           016.txt
|   |   |   |           017.png
|   |   |   |           017.txt
|   |   |   |           summary.json
|   |   |   |           
|   |   |   \---train
|   |   |       \---good
|   |   |               000.png
|   |   |               000.txt
|   |   |               001.png
|   |   |               001.txt
|   |   |               002.png
|   |   |               002.txt
|   |   |               003.png
|   |   |               003.txt
|   |   |               004.png
|   |   |               004.txt
|   |   |               005.png
|   |   |               005.txt
|   |   |               006.png
|   |   |               006.txt
|   |   |               007.png
|   |   |               007.txt
|   |   |               008.png
|   |   |               008.txt
|   |   |               009.png
|   |   |               009.txt
|   |   |               010.png
|   |   |               010.txt
|   |   |               011.png
|   |   |               011.txt
|   |   |               012.png
|   |   |               012.txt
|   |   |               013.png
|   |   |               013.txt
|   |   |               014.png
|   |   |               014.txt
|   |   |               015.png
|   |   |               015.txt
|   |   |               016.png
|   |   |               016.txt
|   |   |               017.png
|   |   |               017.txt
|   |   |               018.png
|   |   |               018.txt
|   |   |               019.png
|   |   |               019.txt
|   |   |               020.png
|   |   |               020.txt
|   |   |               021.png
|   |   |               021.txt
|   |   |               022.png
|   |   |               022.txt
|   |   |               023.png
|   |   |               023.txt
|   |   |               024.png
|   |   |               024.txt
|   |   |               025.png
|   |   |               025.txt
|   |   |               026.png
|   |   |               026.txt
|   |   |               027.png
|   |   |               027.txt
|   |   |               028.png
|   |   |               028.txt
|   |   |               029.png
|   |   |               029.txt
|   |   |               030.png
|   |   |               030.txt
|   |   |               031.png
|   |   |               031.txt
|   |   |               032.png
|   |   |               032.txt
|   |   |               033.png
|   |   |               033.txt
|   |   |               034.png
|   |   |               034.txt
|   |   |               035.png
|   |   |               035.txt
|   |   |               036.png
|   |   |               036.txt
|   |   |               037.png
|   |   |               037.txt
|   |   |               038.png
|   |   |               038.txt
|   |   |               039.png
|   |   |               039.txt
|   |   |               040.png
|   |   |               040.txt
|   |   |               041.png
|   |   |               041.txt
|   |   |               042.png
|   |   |               042.txt
|   |   |               043.png
|   |   |               043.txt
|   |   |               044.png
|   |   |               044.txt
|   |   |               045.png
|   |   |               045.txt
|   |   |               046.png
|   |   |               046.txt
|   |   |               047.png
|   |   |               047.txt
|   |   |               048.png
|   |   |               048.txt
|   |   |               049.png
|   |   |               049.txt
|   |   |               050.png
|   |   |               050.txt
|   |   |               051.png
|   |   |               051.txt
|   |   |               052.png
|   |   |               052.txt
|   |   |               053.png
|   |   |               053.txt
|   |   |               054.png
|   |   |               054.txt
|   |   |               055.png
|   |   |               055.txt
|   |   |               056.png
|   |   |               056.txt
|   |   |               057.png
|   |   |               057.txt
|   |   |               058.png
|   |   |               058.txt
|   |   |               059.png
|   |   |               059.txt
|   |   |               060.png
|   |   |               060.txt
|   |   |               061.png
|   |   |               061.txt
|   |   |               062.png
|   |   |               062.txt
|   |   |               063.png
|   |   |               063.txt
|   |   |               064.png
|   |   |               064.txt
|   |   |               065.png
|   |   |               065.txt
|   |   |               066.png
|   |   |               066.txt
|   |   |               067.png
|   |   |               067.txt
|   |   |               068.png
|   |   |               068.txt
|   |   |               069.png
|   |   |               069.txt
|   |   |               070.png
|   |   |               070.txt
|   |   |               071.png
|   |   |               071.txt
|   |   |               072.png
|   |   |               072.txt
|   |   |               073.png
|   |   |               073.txt
|   |   |               074.png
|   |   |               074.txt
|   |   |               075.png
|   |   |               075.txt
|   |   |               076.png
|   |   |               076.txt
|   |   |               077.png
|   |   |               077.txt
|   |   |               078.png
|   |   |               078.txt
|   |   |               079.png
|   |   |               079.txt
|   |   |               080.png
|   |   |               080.txt
|   |   |               081.png
|   |   |               081.txt
|   |   |               082.png
|   |   |               082.txt
|   |   |               083.png
|   |   |               083.txt
|   |   |               084.png
|   |   |               084.txt
|   |   |               085.png
|   |   |               085.txt
|   |   |               086.png
|   |   |               086.txt
|   |   |               087.png
|   |   |               087.txt
|   |   |               088.png
|   |   |               088.txt
|   |   |               089.png
|   |   |               089.txt
|   |   |               090.png
|   |   |               090.txt
|   |   |               091.png
|   |   |               091.txt
|   |   |               092.png
|   |   |               092.txt
|   |   |               093.png
|   |   |               093.txt
|   |   |               094.png
|   |   |               094.txt
|   |   |               095.png
|   |   |               095.txt
|   |   |               096.png
|   |   |               096.txt
|   |   |               097.png
|   |   |               097.txt
|   |   |               098.png
|   |   |               098.txt
|   |   |               099.png
|   |   |               099.txt
|   |   |               100.png
|   |   |               100.txt
|   |   |               101.png
|   |   |               101.txt
|   |   |               102.png
|   |   |               102.txt
|   |   |               103.png
|   |   |               103.txt
|   |   |               104.png
|   |   |               104.txt
|   |   |               105.png
|   |   |               105.txt
|   |   |               106.png
|   |   |               106.txt
|   |   |               107.png
|   |   |               107.txt
|   |   |               108.png
|   |   |               108.txt
|   |   |               109.png
|   |   |               109.txt
|   |   |               110.png
|   |   |               110.txt
|   |   |               111.png
|   |   |               111.txt
|   |   |               112.png
|   |   |               112.txt
|   |   |               113.png
|   |   |               113.txt
|   |   |               114.png
|   |   |               114.txt
|   |   |               115.png
|   |   |               115.txt
|   |   |               116.png
|   |   |               116.txt
|   |   |               117.png
|   |   |               117.txt
|   |   |               118.png
|   |   |               118.txt
|   |   |               119.png
|   |   |               119.txt
|   |   |               120.png
|   |   |               120.txt
|   |   |               121.png
|   |   |               121.txt
|   |   |               122.png
|   |   |               122.txt
|   |   |               123.png
|   |   |               123.txt
|   |   |               124.png
|   |   |               124.txt
|   |   |               125.png
|   |   |               125.txt
|   |   |               126.png
|   |   |               126.txt
|   |   |               127.png
|   |   |               127.txt
|   |   |               128.png
|   |   |               128.txt
|   |   |               129.png
|   |   |               129.txt
|   |   |               130.png
|   |   |               130.txt
|   |   |               131.png
|   |   |               131.txt
|   |   |               132.png
|   |   |               132.txt
|   |   |               133.png
|   |   |               133.txt
|   |   |               134.png
|   |   |               134.txt
|   |   |               135.png
|   |   |               135.txt
|   |   |               136.png
|   |   |               136.txt
|   |   |               137.png
|   |   |               137.txt
|   |   |               138.png
|   |   |               138.txt
|   |   |               139.png
|   |   |               139.txt
|   |   |               140.png
|   |   |               140.txt
|   |   |               141.png
|   |   |               141.txt
|   |   |               142.png
|   |   |               142.txt
|   |   |               143.png
|   |   |               143.txt
|   |   |               144.png
|   |   |               144.txt
|   |   |               145.png
|   |   |               145.txt
|   |   |               146.png
|   |   |               146.txt
|   |   |               147.png
|   |   |               147.txt
|   |   |               148.png
|   |   |               148.txt
|   |   |               149.png
|   |   |               149.txt
|   |   |               150.png
|   |   |               150.txt
|   |   |               151.png
|   |   |               151.txt
|   |   |               152.png
|   |   |               152.txt
|   |   |               153.png
|   |   |               153.txt
|   |   |               154.png
|   |   |               154.txt
|   |   |               155.png
|   |   |               155.txt
|   |   |               156.png
|   |   |               156.txt
|   |   |               157.png
|   |   |               157.txt
|   |   |               158.png
|   |   |               158.txt
|   |   |               159.png
|   |   |               159.txt
|   |   |               160.png
|   |   |               160.txt
|   |   |               161.png
|   |   |               161.txt
|   |   |               162.png
|   |   |               162.txt
|   |   |               163.png
|   |   |               163.txt
|   |   |               164.png
|   |   |               164.txt
|   |   |               165.png
|   |   |               165.txt
|   |   |               166.png
|   |   |               166.txt
|   |   |               167.png
|   |   |               167.txt
|   |   |               168.png
|   |   |               168.txt
|   |   |               169.png
|   |   |               169.txt
|   |   |               170.png
|   |   |               170.txt
|   |   |               171.png
|   |   |               171.txt
|   |   |               172.png
|   |   |               172.txt
|   |   |               173.png
|   |   |               173.txt
|   |   |               174.png
|   |   |               174.txt
|   |   |               175.png
|   |   |               175.txt
|   |   |               176.png
|   |   |               176.txt
|   |   |               177.png
|   |   |               177.txt
|   |   |               178.png
|   |   |               178.txt
|   |   |               179.png
|   |   |               179.txt
|   |   |               180.png
|   |   |               180.txt
|   |   |               181.png
|   |   |               181.txt
|   |   |               182.png
|   |   |               182.txt
|   |   |               183.png
|   |   |               183.txt
|   |   |               184.png
|   |   |               184.txt
|   |   |               185.png
|   |   |               185.txt
|   |   |               186.png
|   |   |               186.txt
|   |   |               187.png
|   |   |               187.txt
|   |   |               188.png
|   |   |               188.txt
|   |   |               189.png
|   |   |               189.txt
|   |   |               190.png
|   |   |               190.txt
|   |   |               191.png
|   |   |               191.txt
|   |   |               192.png
|   |   |               192.txt
|   |   |               193.png
|   |   |               193.txt
|   |   |               194.png
|   |   |               194.txt
|   |   |               195.png
|   |   |               195.txt
|   |   |               196.png
|   |   |               196.txt
|   |   |               197.png
|   |   |               197.txt
|   |   |               198.png
|   |   |               198.txt
|   |   |               199.png
|   |   |               199.txt
|   |   |               200.png
|   |   |               200.txt
|   |   |               201.png
|   |   |               201.txt
|   |   |               202.png
|   |   |               202.txt
|   |   |               203.png
|   |   |               203.txt
|   |   |               204.png
|   |   |               204.txt
|   |   |               205.png
|   |   |               205.txt
|   |   |               206.png
|   |   |               206.txt
|   |   |               207.png
|   |   |               207.txt
|   |   |               208.png
|   |   |               208.txt
|   |   |               209.png
|   |   |               209.txt
|   |   |               210.png
|   |   |               210.txt
|   |   |               211.png
|   |   |               211.txt
|   |   |               212.png
|   |   |               212.txt
|   |   |               213.png
|   |   |               213.txt
|   |   |               214.png
|   |   |               214.txt
|   |   |               215.png
|   |   |               215.txt
|   |   |               216.png
|   |   |               216.txt
|   |   |               217.png
|   |   |               217.txt
|   |   |               218.png
|   |   |               218.txt
|   |   |               219.png
|   |   |               219.txt
|   |   |               220.png
|   |   |               220.txt
|   |   |               221.png
|   |   |               221.txt
|   |   |               222.png
|   |   |               222.txt
|   |   |               223.png
|   |   |               223.txt
|   |   |               224.png
|   |   |               224.txt
|   |   |               225.png
|   |   |               225.txt
|   |   |               226.png
|   |   |               226.txt
|   |   |               227.png
|   |   |               227.txt
|   |   |               228.png
|   |   |               228.txt
|   |   |               229.png
|   |   |               229.txt
|   |   |               230.png
|   |   |               230.txt
|   |   |               231.png
|   |   |               231.txt
|   |   |               232.png
|   |   |               232.txt
|   |   |               233.png
|   |   |               233.txt
|   |   |               234.png
|   |   |               234.txt
|   |   |               235.png
|   |   |               235.txt
|   |   |               236.png
|   |   |               236.txt
|   |   |               237.png
|   |   |               237.txt
|   |   |               238.png
|   |   |               238.txt
|   |   |               239.png
|   |   |               239.txt
|   |   |               240.png
|   |   |               240.txt
|   |   |               241.png
|   |   |               241.txt
|   |   |               242.png
|   |   |               242.txt
|   |   |               243.png
|   |   |               243.txt
|   |   |               244.png
|   |   |               244.txt
|   |   |               summary.json
|   |   |               
|   |   +---metal_nut
|   |   |   |   license.txt
|   |   |   |   normal_captions_index.json
|   |   |   |   readme.txt
|   |   |   |   
|   |   |   +---ground_truth
|   |   |   |   +---bent
|   |   |   |   |       000_mask.png
|   |   |   |   |       001_mask.png
|   |   |   |   |       002_mask.png
|   |   |   |   |       003_mask.png
|   |   |   |   |       004_mask.png
|   |   |   |   |       005_mask.png
|   |   |   |   |       006_mask.png
|   |   |   |   |       007_mask.png
|   |   |   |   |       008_mask.png
|   |   |   |   |       009_mask.png
|   |   |   |   |       010_mask.png
|   |   |   |   |       011_mask.png
|   |   |   |   |       012_mask.png
|   |   |   |   |       013_mask.png
|   |   |   |   |       014_mask.png
|   |   |   |   |       015_mask.png
|   |   |   |   |       016_mask.png
|   |   |   |   |       017_mask.png
|   |   |   |   |       018_mask.png
|   |   |   |   |       019_mask.png
|   |   |   |   |       020_mask.png
|   |   |   |   |       021_mask.png
|   |   |   |   |       022_mask.png
|   |   |   |   |       023_mask.png
|   |   |   |   |       024_mask.png
|   |   |   |   |       
|   |   |   |   +---color
|   |   |   |   |       000_mask.png
|   |   |   |   |       001_mask.png
|   |   |   |   |       002_mask.png
|   |   |   |   |       003_mask.png
|   |   |   |   |       004_mask.png
|   |   |   |   |       005_mask.png
|   |   |   |   |       006_mask.png
|   |   |   |   |       007_mask.png
|   |   |   |   |       008_mask.png
|   |   |   |   |       009_mask.png
|   |   |   |   |       010_mask.png
|   |   |   |   |       011_mask.png
|   |   |   |   |       012_mask.png
|   |   |   |   |       013_mask.png
|   |   |   |   |       014_mask.png
|   |   |   |   |       015_mask.png
|   |   |   |   |       016_mask.png
|   |   |   |   |       017_mask.png
|   |   |   |   |       018_mask.png
|   |   |   |   |       019_mask.png
|   |   |   |   |       020_mask.png
|   |   |   |   |       021_mask.png
|   |   |   |   |       
|   |   |   |   +---flip
|   |   |   |   |       000_mask.png
|   |   |   |   |       001_mask.png
|   |   |   |   |       002_mask.png
|   |   |   |   |       003_mask.png
|   |   |   |   |       004_mask.png
|   |   |   |   |       005_mask.png
|   |   |   |   |       006_mask.png
|   |   |   |   |       007_mask.png
|   |   |   |   |       008_mask.png
|   |   |   |   |       009_mask.png
|   |   |   |   |       010_mask.png
|   |   |   |   |       011_mask.png
|   |   |   |   |       012_mask.png
|   |   |   |   |       013_mask.png
|   |   |   |   |       014_mask.png
|   |   |   |   |       015_mask.png
|   |   |   |   |       016_mask.png
|   |   |   |   |       017_mask.png
|   |   |   |   |       018_mask.png
|   |   |   |   |       019_mask.png
|   |   |   |   |       020_mask.png
|   |   |   |   |       021_mask.png
|   |   |   |   |       022_mask.png
|   |   |   |   |       
|   |   |   |   \---scratch
|   |   |   |           000_mask.png
|   |   |   |           001_mask.png
|   |   |   |           002_mask.png
|   |   |   |           003_mask.png
|   |   |   |           004_mask.png
|   |   |   |           005_mask.png
|   |   |   |           006_mask.png
|   |   |   |           007_mask.png
|   |   |   |           008_mask.png
|   |   |   |           009_mask.png
|   |   |   |           010_mask.png
|   |   |   |           011_mask.png
|   |   |   |           012_mask.png
|   |   |   |           013_mask.png
|   |   |   |           014_mask.png
|   |   |   |           015_mask.png
|   |   |   |           016_mask.png
|   |   |   |           017_mask.png
|   |   |   |           018_mask.png
|   |   |   |           019_mask.png
|   |   |   |           020_mask.png
|   |   |   |           021_mask.png
|   |   |   |           022_mask.png
|   |   |   |           
|   |   |   +---test
|   |   |   |   +---bent
|   |   |   |   |       000.png
|   |   |   |   |       000.txt
|   |   |   |   |       001.png
|   |   |   |   |       001.txt
|   |   |   |   |       002.png
|   |   |   |   |       002.txt
|   |   |   |   |       003.png
|   |   |   |   |       003.txt
|   |   |   |   |       004.png
|   |   |   |   |       004.txt
|   |   |   |   |       005.png
|   |   |   |   |       005.txt
|   |   |   |   |       006.png
|   |   |   |   |       006.txt
|   |   |   |   |       007.png
|   |   |   |   |       007.txt
|   |   |   |   |       008.png
|   |   |   |   |       008.txt
|   |   |   |   |       009.png
|   |   |   |   |       009.txt
|   |   |   |   |       010.png
|   |   |   |   |       010.txt
|   |   |   |   |       011.png
|   |   |   |   |       011.txt
|   |   |   |   |       012.png
|   |   |   |   |       012.txt
|   |   |   |   |       013.png
|   |   |   |   |       013.txt
|   |   |   |   |       014.png
|   |   |   |   |       014.txt
|   |   |   |   |       015.png
|   |   |   |   |       015.txt
|   |   |   |   |       016.png
|   |   |   |   |       016.txt
|   |   |   |   |       017.png
|   |   |   |   |       017.txt
|   |   |   |   |       018.png
|   |   |   |   |       018.txt
|   |   |   |   |       019.png
|   |   |   |   |       019.txt
|   |   |   |   |       020.png
|   |   |   |   |       020.txt
|   |   |   |   |       021.png
|   |   |   |   |       021.txt
|   |   |   |   |       022.png
|   |   |   |   |       022.txt
|   |   |   |   |       023.png
|   |   |   |   |       023.txt
|   |   |   |   |       024.png
|   |   |   |   |       024.txt
|   |   |   |   |       summary.json
|   |   |   |   |       
|   |   |   |   +---color
|   |   |   |   |       000.png
|   |   |   |   |       000.txt
|   |   |   |   |       001.png
|   |   |   |   |       001.txt
|   |   |   |   |       002.png
|   |   |   |   |       002.txt
|   |   |   |   |       003.png
|   |   |   |   |       003.txt
|   |   |   |   |       004.png
|   |   |   |   |       004.txt
|   |   |   |   |       005.png
|   |   |   |   |       005.txt
|   |   |   |   |       006.png
|   |   |   |   |       006.txt
|   |   |   |   |       007.png
|   |   |   |   |       007.txt
|   |   |   |   |       008.png
|   |   |   |   |       008.txt
|   |   |   |   |       009.png
|   |   |   |   |       009.txt
|   |   |   |   |       010.png
|   |   |   |   |       010.txt
|   |   |   |   |       011.png
|   |   |   |   |       011.txt
|   |   |   |   |       012.png
|   |   |   |   |       012.txt
|   |   |   |   |       013.png
|   |   |   |   |       013.txt
|   |   |   |   |       014.png
|   |   |   |   |       014.txt
|   |   |   |   |       015.png
|   |   |   |   |       015.txt
|   |   |   |   |       016.png
|   |   |   |   |       016.txt
|   |   |   |   |       017.png
|   |   |   |   |       017.txt
|   |   |   |   |       018.png
|   |   |   |   |       018.txt
|   |   |   |   |       019.png
|   |   |   |   |       019.txt
|   |   |   |   |       020.png
|   |   |   |   |       020.txt
|   |   |   |   |       021.png
|   |   |   |   |       021.txt
|   |   |   |   |       summary.json
|   |   |   |   |       
|   |   |   |   +---flip
|   |   |   |   |       000.png
|   |   |   |   |       000.txt
|   |   |   |   |       001.png
|   |   |   |   |       001.txt
|   |   |   |   |       002.png
|   |   |   |   |       002.txt
|   |   |   |   |       003.png
|   |   |   |   |       003.txt
|   |   |   |   |       004.png
|   |   |   |   |       004.txt
|   |   |   |   |       005.png
|   |   |   |   |       005.txt
|   |   |   |   |       006.png
|   |   |   |   |       006.txt
|   |   |   |   |       007.png
|   |   |   |   |       007.txt
|   |   |   |   |       008.png
|   |   |   |   |       008.txt
|   |   |   |   |       009.png
|   |   |   |   |       009.txt
|   |   |   |   |       010.png
|   |   |   |   |       010.txt
|   |   |   |   |       011.png
|   |   |   |   |       011.txt
|   |   |   |   |       012.png
|   |   |   |   |       012.txt
|   |   |   |   |       013.png
|   |   |   |   |       013.txt
|   |   |   |   |       014.png
|   |   |   |   |       014.txt
|   |   |   |   |       015.png
|   |   |   |   |       015.txt
|   |   |   |   |       016.png
|   |   |   |   |       016.txt
|   |   |   |   |       017.png
|   |   |   |   |       017.txt
|   |   |   |   |       018.png
|   |   |   |   |       018.txt
|   |   |   |   |       019.png
|   |   |   |   |       019.txt
|   |   |   |   |       020.png
|   |   |   |   |       020.txt
|   |   |   |   |       021.png
|   |   |   |   |       021.txt
|   |   |   |   |       022.png
|   |   |   |   |       022.txt
|   |   |   |   |       summary.json
|   |   |   |   |       
|   |   |   |   +---good
|   |   |   |   |       000.png
|   |   |   |   |       000.txt
|   |   |   |   |       001.png
|   |   |   |   |       001.txt
|   |   |   |   |       002.png
|   |   |   |   |       002.txt
|   |   |   |   |       003.png
|   |   |   |   |       003.txt
|   |   |   |   |       004.png
|   |   |   |   |       004.txt
|   |   |   |   |       005.png
|   |   |   |   |       005.txt
|   |   |   |   |       006.png
|   |   |   |   |       006.txt
|   |   |   |   |       007.png
|   |   |   |   |       007.txt
|   |   |   |   |       008.png
|   |   |   |   |       008.txt
|   |   |   |   |       009.png
|   |   |   |   |       009.txt
|   |   |   |   |       010.png
|   |   |   |   |       010.txt
|   |   |   |   |       011.png
|   |   |   |   |       011.txt
|   |   |   |   |       012.png
|   |   |   |   |       012.txt
|   |   |   |   |       013.png
|   |   |   |   |       013.txt
|   |   |   |   |       014.png
|   |   |   |   |       014.txt
|   |   |   |   |       015.png
|   |   |   |   |       015.txt
|   |   |   |   |       016.png
|   |   |   |   |       016.txt
|   |   |   |   |       017.png
|   |   |   |   |       017.txt
|   |   |   |   |       018.png
|   |   |   |   |       018.txt
|   |   |   |   |       019.png
|   |   |   |   |       019.txt
|   |   |   |   |       020.png
|   |   |   |   |       020.txt
|   |   |   |   |       021.png
|   |   |   |   |       021.txt
|   |   |   |   |       summary.json
|   |   |   |   |       
|   |   |   |   \---scratch
|   |   |   |           000.png
|   |   |   |           000.txt
|   |   |   |           001.png
|   |   |   |           001.txt
|   |   |   |           002.png
|   |   |   |           002.txt
|   |   |   |           003.png
|   |   |   |           003.txt
|   |   |   |           004.png
|   |   |   |           004.txt
|   |   |   |           005.png
|   |   |   |           005.txt
|   |   |   |           006.png
|   |   |   |           006.txt
|   |   |   |           007.png
|   |   |   |           007.txt
|   |   |   |           008.png
|   |   |   |           008.txt
|   |   |   |           009.png
|   |   |   |           009.txt
|   |   |   |           010.png
|   |   |   |           010.txt
|   |   |   |           011.png
|   |   |   |           011.txt
|   |   |   |           012.png
|   |   |   |           012.txt
|   |   |   |           013.png
|   |   |   |           013.txt
|   |   |   |           014.png
|   |   |   |           014.txt
|   |   |   |           015.png
|   |   |   |           015.txt
|   |   |   |           016.png
|   |   |   |           016.txt
|   |   |   |           017.png
|   |   |   |           017.txt
|   |   |   |           018.png
|   |   |   |           018.txt
|   |   |   |           019.png
|   |   |   |           019.txt
|   |   |   |           020.png
|   |   |   |           020.txt
|   |   |   |           021.png
|   |   |   |           021.txt
|   |   |   |           022.png
|   |   |   |           022.txt
|   |   |   |           summary.json
|   |   |   |           
|   |   |   \---train
|   |   |       \---good
|   |   |               000.png
|   |   |               000.txt
|   |   |               001.png
|   |   |               001.txt
|   |   |               002.png
|   |   |               002.txt
|   |   |               003.png
|   |   |               003.txt
|   |   |               004.png
|   |   |               004.txt
|   |   |               005.png
|   |   |               005.txt
|   |   |               006.png
|   |   |               006.txt
|   |   |               007.png
|   |   |               007.txt
|   |   |               008.png
|   |   |               008.txt
|   |   |               009.png
|   |   |               009.txt
|   |   |               010.png
|   |   |               010.txt
|   |   |               011.png
|   |   |               011.txt
|   |   |               012.png
|   |   |               012.txt
|   |   |               013.png
|   |   |               013.txt
|   |   |               014.png
|   |   |               014.txt
|   |   |               015.png
|   |   |               015.txt
|   |   |               016.png
|   |   |               016.txt
|   |   |               017.png
|   |   |               017.txt
|   |   |               018.png
|   |   |               018.txt
|   |   |               019.png
|   |   |               019.txt
|   |   |               020.png
|   |   |               020.txt
|   |   |               021.png
|   |   |               021.txt
|   |   |               022.png
|   |   |               022.txt
|   |   |               023.png
|   |   |               023.txt
|   |   |               024.png
|   |   |               024.txt
|   |   |               025.png
|   |   |               025.txt
|   |   |               026.png
|   |   |               026.txt
|   |   |               027.png
|   |   |               027.txt
|   |   |               028.png
|   |   |               028.txt
|   |   |               029.png
|   |   |               029.txt
|   |   |               030.png
|   |   |               030.txt
|   |   |               031.png
|   |   |               031.txt
|   |   |               032.png
|   |   |               032.txt
|   |   |               033.png
|   |   |               033.txt
|   |   |               034.png
|   |   |               034.txt
|   |   |               035.png
|   |   |               035.txt
|   |   |               036.png
|   |   |               036.txt
|   |   |               037.png
|   |   |               037.txt
|   |   |               038.png
|   |   |               038.txt
|   |   |               039.png
|   |   |               039.txt
|   |   |               040.png
|   |   |               040.txt
|   |   |               041.png
|   |   |               041.txt
|   |   |               042.png
|   |   |               042.txt
|   |   |               043.png
|   |   |               043.txt
|   |   |               044.png
|   |   |               044.txt
|   |   |               045.png
|   |   |               045.txt
|   |   |               046.png
|   |   |               046.txt
|   |   |               047.png
|   |   |               047.txt
|   |   |               048.png
|   |   |               048.txt
|   |   |               049.png
|   |   |               049.txt
|   |   |               050.png
|   |   |               050.txt
|   |   |               051.png
|   |   |               051.txt
|   |   |               052.png
|   |   |               052.txt
|   |   |               053.png
|   |   |               053.txt
|   |   |               054.png
|   |   |               054.txt
|   |   |               055.png
|   |   |               055.txt
|   |   |               056.png
|   |   |               056.txt
|   |   |               057.png
|   |   |               057.txt
|   |   |               058.png
|   |   |               058.txt
|   |   |               059.png
|   |   |               059.txt
|   |   |               060.png
|   |   |               060.txt
|   |   |               061.png
|   |   |               061.txt
|   |   |               062.png
|   |   |               062.txt
|   |   |               063.png
|   |   |               063.txt
|   |   |               064.png
|   |   |               064.txt
|   |   |               065.png
|   |   |               065.txt
|   |   |               066.png
|   |   |               066.txt
|   |   |               067.png
|   |   |               067.txt
|   |   |               068.png
|   |   |               068.txt
|   |   |               069.png
|   |   |               069.txt
|   |   |               070.png
|   |   |               070.txt
|   |   |               071.png
|   |   |               071.txt
|   |   |               072.png
|   |   |               072.txt
|   |   |               073.png
|   |   |               073.txt
|   |   |               074.png
|   |   |               074.txt
|   |   |               075.png
|   |   |               075.txt
|   |   |               076.png
|   |   |               076.txt
|   |   |               077.png
|   |   |               077.txt
|   |   |               078.png
|   |   |               078.txt
|   |   |               079.png
|   |   |               079.txt
|   |   |               080.png
|   |   |               080.txt
|   |   |               081.png
|   |   |               081.txt
|   |   |               082.png
|   |   |               082.txt
|   |   |               083.png
|   |   |               083.txt
|   |   |               084.png
|   |   |               084.txt
|   |   |               085.png
|   |   |               085.txt
|   |   |               086.png
|   |   |               086.txt
|   |   |               087.png
|   |   |               087.txt
|   |   |               088.png
|   |   |               088.txt
|   |   |               089.png
|   |   |               089.txt
|   |   |               090.png
|   |   |               090.txt
|   |   |               091.png
|   |   |               091.txt
|   |   |               092.png
|   |   |               092.txt
|   |   |               093.png
|   |   |               093.txt
|   |   |               094.png
|   |   |               094.txt
|   |   |               095.png
|   |   |               095.txt
|   |   |               096.png
|   |   |               096.txt
|   |   |               097.png
|   |   |               097.txt
|   |   |               098.png
|   |   |               098.txt
|   |   |               099.png
|   |   |               099.txt
|   |   |               100.png
|   |   |               100.txt
|   |   |               101.png
|   |   |               101.txt
|   |   |               102.png
|   |   |               102.txt
|   |   |               103.png
|   |   |               103.txt
|   |   |               104.png
|   |   |               104.txt
|   |   |               105.png
|   |   |               105.txt
|   |   |               106.png
|   |   |               106.txt
|   |   |               107.png
|   |   |               107.txt
|   |   |               108.png
|   |   |               108.txt
|   |   |               109.png
|   |   |               109.txt
|   |   |               110.png
|   |   |               110.txt
|   |   |               111.png
|   |   |               111.txt
|   |   |               112.png
|   |   |               112.txt
|   |   |               113.png
|   |   |               113.txt
|   |   |               114.png
|   |   |               114.txt
|   |   |               115.png
|   |   |               115.txt
|   |   |               116.png
|   |   |               116.txt
|   |   |               117.png
|   |   |               117.txt
|   |   |               118.png
|   |   |               118.txt
|   |   |               119.png
|   |   |               119.txt
|   |   |               120.png
|   |   |               120.txt
|   |   |               121.png
|   |   |               121.txt
|   |   |               122.png
|   |   |               122.txt
|   |   |               123.png
|   |   |               123.txt
|   |   |               124.png
|   |   |               124.txt
|   |   |               125.png
|   |   |               125.txt
|   |   |               126.png
|   |   |               126.txt
|   |   |               127.png
|   |   |               127.txt
|   |   |               128.png
|   |   |               128.txt
|   |   |               129.png
|   |   |               129.txt
|   |   |               130.png
|   |   |               130.txt
|   |   |               131.png
|   |   |               131.txt
|   |   |               132.png
|   |   |               132.txt
|   |   |               133.png
|   |   |               133.txt
|   |   |               134.png
|   |   |               134.txt
|   |   |               135.png
|   |   |               135.txt
|   |   |               136.png
|   |   |               136.txt
|   |   |               137.png
|   |   |               137.txt
|   |   |               138.png
|   |   |               138.txt
|   |   |               139.png
|   |   |               139.txt
|   |   |               140.png
|   |   |               140.txt
|   |   |               141.png
|   |   |               141.txt
|   |   |               142.png
|   |   |               142.txt
|   |   |               143.png
|   |   |               143.txt
|   |   |               144.png
|   |   |               144.txt
|   |   |               145.png
|   |   |               145.txt
|   |   |               146.png
|   |   |               146.txt
|   |   |               147.png
|   |   |               147.txt
|   |   |               148.png
|   |   |               148.txt
|   |   |               149.png
|   |   |               149.txt
|   |   |               150.png
|   |   |               150.txt
|   |   |               151.png
|   |   |               151.txt
|   |   |               152.png
|   |   |               152.txt
|   |   |               153.png
|   |   |               153.txt
|   |   |               154.png
|   |   |               154.txt
|   |   |               155.png
|   |   |               155.txt
|   |   |               156.png
|   |   |               156.txt
|   |   |               157.png
|   |   |               157.txt
|   |   |               158.png
|   |   |               158.txt
|   |   |               159.png
|   |   |               159.txt
|   |   |               160.png
|   |   |               160.txt
|   |   |               161.png
|   |   |               161.txt
|   |   |               162.png
|   |   |               162.txt
|   |   |               163.png
|   |   |               163.txt
|   |   |               164.png
|   |   |               164.txt
|   |   |               165.png
|   |   |               165.txt
|   |   |               166.png
|   |   |               166.txt
|   |   |               167.png
|   |   |               167.txt
|   |   |               168.png
|   |   |               168.txt
|   |   |               169.png
|   |   |               169.txt
|   |   |               170.png
|   |   |               170.txt
|   |   |               171.png
|   |   |               171.txt
|   |   |               172.png
|   |   |               172.txt
|   |   |               173.png
|   |   |               173.txt
|   |   |               174.png
|   |   |               174.txt
|   |   |               175.png
|   |   |               175.txt
|   |   |               176.png
|   |   |               176.txt
|   |   |               177.png
|   |   |               177.txt
|   |   |               178.png
|   |   |               178.txt
|   |   |               179.png
|   |   |               179.txt
|   |   |               180.png
|   |   |               180.txt
|   |   |               181.png
|   |   |               181.txt
|   |   |               182.png
|   |   |               182.txt
|   |   |               183.png
|   |   |               183.txt
|   |   |               184.png
|   |   |               184.txt
|   |   |               185.png
|   |   |               185.txt
|   |   |               186.png
|   |   |               186.txt
|   |   |               187.png
|   |   |               187.txt
|   |   |               188.png
|   |   |               188.txt
|   |   |               189.png
|   |   |               189.txt
|   |   |               190.png
|   |   |               190.txt
|   |   |               191.png
|   |   |               191.txt
|   |   |               192.png
|   |   |               192.txt
|   |   |               193.png
|   |   |               193.txt
|   |   |               194.png
|   |   |               194.txt
|   |   |               195.png
|   |   |               195.txt
|   |   |               196.png
|   |   |               196.txt
|   |   |               197.png
|   |   |               197.txt
|   |   |               198.png
|   |   |               198.txt
|   |   |               199.png
|   |   |               199.txt
|   |   |               200.png
|   |   |               200.txt
|   |   |               201.png
|   |   |               201.txt
|   |   |               202.png
|   |   |               202.txt
|   |   |               203.png
|   |   |               203.txt
|   |   |               204.png
|   |   |               204.txt
|   |   |               205.png
|   |   |               205.txt
|   |   |               206.png
|   |   |               206.txt
|   |   |               207.png
|   |   |               207.txt
|   |   |               208.png
|   |   |               208.txt
|   |   |               209.png
|   |   |               209.txt
|   |   |               210.png
|   |   |               210.txt
|   |   |               211.png
|   |   |               211.txt
|   |   |               212.png
|   |   |               212.txt
|   |   |               213.png
|   |   |               213.txt
|   |   |               214.png
|   |   |               214.txt
|   |   |               215.png
|   |   |               215.txt
|   |   |               216.png
|   |   |               216.txt
|   |   |               217.png
|   |   |               217.txt
|   |   |               218.png
|   |   |               218.txt
|   |   |               219.png
|   |   |               219.txt
|   |   |               summary.json
|   |   |               
|   |   +---pill
|   |   |   |   license.txt
|   |   |   |   normal_captions_index.json
|   |   |   |   readme.txt
|   |   |   |   
|   |   |   +---ground_truth
|   |   |   |   +---color
|   |   |   |   |       000_mask.png
|   |   |   |   |       001_mask.png
|   |   |   |   |       002_mask.png
|   |   |   |   |       003_mask.png
|   |   |   |   |       004_mask.png
|   |   |   |   |       005_mask.png
|   |   |   |   |       006_mask.png
|   |   |   |   |       007_mask.png
|   |   |   |   |       008_mask.png
|   |   |   |   |       009_mask.png
|   |   |   |   |       010_mask.png
|   |   |   |   |       011_mask.png
|   |   |   |   |       012_mask.png
|   |   |   |   |       013_mask.png
|   |   |   |   |       014_mask.png
|   |   |   |   |       015_mask.png
|   |   |   |   |       016_mask.png
|   |   |   |   |       017_mask.png
|   |   |   |   |       018_mask.png
|   |   |   |   |       019_mask.png
|   |   |   |   |       020_mask.png
|   |   |   |   |       021_mask.png
|   |   |   |   |       022_mask.png
|   |   |   |   |       023_mask.png
|   |   |   |   |       024_mask.png
|   |   |   |   |       
|   |   |   |   +---combined
|   |   |   |   |       000_mask.png
|   |   |   |   |       001_mask.png
|   |   |   |   |       002_mask.png
|   |   |   |   |       003_mask.png
|   |   |   |   |       004_mask.png
|   |   |   |   |       005_mask.png
|   |   |   |   |       006_mask.png
|   |   |   |   |       007_mask.png
|   |   |   |   |       008_mask.png
|   |   |   |   |       009_mask.png
|   |   |   |   |       010_mask.png
|   |   |   |   |       011_mask.png
|   |   |   |   |       012_mask.png
|   |   |   |   |       013_mask.png
|   |   |   |   |       014_mask.png
|   |   |   |   |       015_mask.png
|   |   |   |   |       016_mask.png
|   |   |   |   |       
|   |   |   |   +---contamination
|   |   |   |   |       000_mask.png
|   |   |   |   |       001_mask.png
|   |   |   |   |       002_mask.png
|   |   |   |   |       003_mask.png
|   |   |   |   |       004_mask.png
|   |   |   |   |       005_mask.png
|   |   |   |   |       006_mask.png
|   |   |   |   |       007_mask.png
|   |   |   |   |       008_mask.png
|   |   |   |   |       009_mask.png
|   |   |   |   |       010_mask.png
|   |   |   |   |       011_mask.png
|   |   |   |   |       012_mask.png
|   |   |   |   |       013_mask.png
|   |   |   |   |       014_mask.png
|   |   |   |   |       015_mask.png
|   |   |   |   |       016_mask.png
|   |   |   |   |       017_mask.png
|   |   |   |   |       018_mask.png
|   |   |   |   |       019_mask.png
|   |   |   |   |       020_mask.png
|   |   |   |   |       
|   |   |   |   +---crack
|   |   |   |   |       000_mask.png
|   |   |   |   |       001_mask.png
|   |   |   |   |       002_mask.png
|   |   |   |   |       003_mask.png
|   |   |   |   |       004_mask.png
|   |   |   |   |       005_mask.png
|   |   |   |   |       006_mask.png
|   |   |   |   |       007_mask.png
|   |   |   |   |       008_mask.png
|   |   |   |   |       009_mask.png
|   |   |   |   |       010_mask.png
|   |   |   |   |       011_mask.png
|   |   |   |   |       012_mask.png
|   |   |   |   |       013_mask.png
|   |   |   |   |       014_mask.png
|   |   |   |   |       015_mask.png
|   |   |   |   |       016_mask.png
|   |   |   |   |       017_mask.png
|   |   |   |   |       018_mask.png
|   |   |   |   |       019_mask.png
|   |   |   |   |       020_mask.png
|   |   |   |   |       021_mask.png
|   |   |   |   |       022_mask.png
|   |   |   |   |       023_mask.png
|   |   |   |   |       024_mask.png
|   |   |   |   |       025_mask.png
|   |   |   |   |       
|   |   |   |   +---faulty_imprint
|   |   |   |   |       000_mask.png
|   |   |   |   |       001_mask.png
|   |   |   |   |       002_mask.png
|   |   |   |   |       003_mask.png
|   |   |   |   |       004_mask.png
|   |   |   |   |       005_mask.png
|   |   |   |   |       006_mask.png
|   |   |   |   |       007_mask.png
|   |   |   |   |       008_mask.png
|   |   |   |   |       009_mask.png
|   |   |   |   |       010_mask.png
|   |   |   |   |       011_mask.png
|   |   |   |   |       012_mask.png
|   |   |   |   |       013_mask.png
|   |   |   |   |       014_mask.png
|   |   |   |   |       015_mask.png
|   |   |   |   |       016_mask.png
|   |   |   |   |       017_mask.png
|   |   |   |   |       018_mask.png
|   |   |   |   |       
|   |   |   |   +---pill_type
|   |   |   |   |       000_mask.png
|   |   |   |   |       001_mask.png
|   |   |   |   |       002_mask.png
|   |   |   |   |       003_mask.png
|   |   |   |   |       004_mask.png
|   |   |   |   |       005_mask.png
|   |   |   |   |       006_mask.png
|   |   |   |   |       007_mask.png
|   |   |   |   |       008_mask.png
|   |   |   |   |       
|   |   |   |   \---scratch
|   |   |   |           000_mask.png
|   |   |   |           001_mask.png
|   |   |   |           002_mask.png
|   |   |   |           003_mask.png
|   |   |   |           004_mask.png
|   |   |   |           005_mask.png
|   |   |   |           006_mask.png
|   |   |   |           007_mask.png
|   |   |   |           008_mask.png
|   |   |   |           009_mask.png
|   |   |   |           010_mask.png
|   |   |   |           011_mask.png
|   |   |   |           012_mask.png
|   |   |   |           013_mask.png
|   |   |   |           014_mask.png
|   |   |   |           015_mask.png
|   |   |   |           016_mask.png
|   |   |   |           017_mask.png
|   |   |   |           018_mask.png
|   |   |   |           019_mask.png
|   |   |   |           020_mask.png
|   |   |   |           021_mask.png
|   |   |   |           022_mask.png
|   |   |   |           023_mask.png
|   |   |   |           
|   |   |   +---test
|   |   |   |   +---color
|   |   |   |   |       000.png
|   |   |   |   |       000.txt
|   |   |   |   |       001.png
|   |   |   |   |       001.txt
|   |   |   |   |       002.png
|   |   |   |   |       002.txt
|   |   |   |   |       003.png
|   |   |   |   |       003.txt
|   |   |   |   |       004.png
|   |   |   |   |       004.txt
|   |   |   |   |       005.png
|   |   |   |   |       005.txt
|   |   |   |   |       006.png
|   |   |   |   |       006.txt
|   |   |   |   |       007.png
|   |   |   |   |       007.txt
|   |   |   |   |       008.png
|   |   |   |   |       008.txt
|   |   |   |   |       009.png
|   |   |   |   |       009.txt
|   |   |   |   |       010.png
|   |   |   |   |       010.txt
|   |   |   |   |       011.png
|   |   |   |   |       011.txt
|   |   |   |   |       012.png
|   |   |   |   |       012.txt
|   |   |   |   |       013.png
|   |   |   |   |       013.txt
|   |   |   |   |       014.png
|   |   |   |   |       014.txt
|   |   |   |   |       015.png
|   |   |   |   |       015.txt
|   |   |   |   |       016.png
|   |   |   |   |       016.txt
|   |   |   |   |       017.png
|   |   |   |   |       017.txt
|   |   |   |   |       018.png
|   |   |   |   |       018.txt
|   |   |   |   |       019.png
|   |   |   |   |       019.txt
|   |   |   |   |       020.png
|   |   |   |   |       020.txt
|   |   |   |   |       021.png
|   |   |   |   |       021.txt
|   |   |   |   |       022.png
|   |   |   |   |       022.txt
|   |   |   |   |       023.png
|   |   |   |   |       023.txt
|   |   |   |   |       024.png
|   |   |   |   |       024.txt
|   |   |   |   |       summary.json
|   |   |   |   |       
|   |   |   |   +---combined
|   |   |   |   |       000.png
|   |   |   |   |       000.txt
|   |   |   |   |       001.png
|   |   |   |   |       001.txt
|   |   |   |   |       002.png
|   |   |   |   |       002.txt
|   |   |   |   |       003.png
|   |   |   |   |       003.txt
|   |   |   |   |       004.png
|   |   |   |   |       004.txt
|   |   |   |   |       005.png
|   |   |   |   |       005.txt
|   |   |   |   |       006.png
|   |   |   |   |       006.txt
|   |   |   |   |       007.png
|   |   |   |   |       007.txt
|   |   |   |   |       008.png
|   |   |   |   |       008.txt
|   |   |   |   |       009.png
|   |   |   |   |       009.txt
|   |   |   |   |       010.png
|   |   |   |   |       010.txt
|   |   |   |   |       011.png
|   |   |   |   |       011.txt
|   |   |   |   |       012.png
|   |   |   |   |       012.txt
|   |   |   |   |       013.png
|   |   |   |   |       013.txt
|   |   |   |   |       014.png
|   |   |   |   |       014.txt
|   |   |   |   |       015.png
|   |   |   |   |       015.txt
|   |   |   |   |       016.png
|   |   |   |   |       016.txt
|   |   |   |   |       summary.json
|   |   |   |   |       
|   |   |   |   +---contamination
|   |   |   |   |       000.png
|   |   |   |   |       000.txt
|   |   |   |   |       001.png
|   |   |   |   |       001.txt
|   |   |   |   |       002.png
|   |   |   |   |       002.txt
|   |   |   |   |       003.png
|   |   |   |   |       003.txt
|   |   |   |   |       004.png
|   |   |   |   |       004.txt
|   |   |   |   |       005.png
|   |   |   |   |       005.txt
|   |   |   |   |       006.png
|   |   |   |   |       006.txt
|   |   |   |   |       007.png
|   |   |   |   |       007.txt
|   |   |   |   |       008.png
|   |   |   |   |       008.txt
|   |   |   |   |       009.png
|   |   |   |   |       009.txt
|   |   |   |   |       010.png
|   |   |   |   |       010.txt
|   |   |   |   |       011.png
|   |   |   |   |       011.txt
|   |   |   |   |       012.png
|   |   |   |   |       012.txt
|   |   |   |   |       013.png
|   |   |   |   |       013.txt
|   |   |   |   |       014.png
|   |   |   |   |       014.txt
|   |   |   |   |       015.png
|   |   |   |   |       015.txt
|   |   |   |   |       016.png
|   |   |   |   |       016.txt
|   |   |   |   |       017.png
|   |   |   |   |       017.txt
|   |   |   |   |       018.png
|   |   |   |   |       018.txt
|   |   |   |   |       019.png
|   |   |   |   |       019.txt
|   |   |   |   |       020.png
|   |   |   |   |       020.txt
|   |   |   |   |       summary.json
|   |   |   |   |       
|   |   |   |   +---crack
|   |   |   |   |       000.png
|   |   |   |   |       000.txt
|   |   |   |   |       001.png
|   |   |   |   |       001.txt
|   |   |   |   |       002.png
|   |   |   |   |       002.txt
|   |   |   |   |       003.png
|   |   |   |   |       003.txt
|   |   |   |   |       004.png
|   |   |   |   |       004.txt
|   |   |   |   |       005.png
|   |   |   |   |       005.txt
|   |   |   |   |       006.png
|   |   |   |   |       006.txt
|   |   |   |   |       007.png
|   |   |   |   |       007.txt
|   |   |   |   |       008.png
|   |   |   |   |       008.txt
|   |   |   |   |       009.png
|   |   |   |   |       009.txt
|   |   |   |   |       010.png
|   |   |   |   |       010.txt
|   |   |   |   |       011.png
|   |   |   |   |       011.txt
|   |   |   |   |       012.png
|   |   |   |   |       012.txt
|   |   |   |   |       013.png
|   |   |   |   |       013.txt
|   |   |   |   |       014.png
|   |   |   |   |       014.txt
|   |   |   |   |       015.png
|   |   |   |   |       015.txt
|   |   |   |   |       016.png
|   |   |   |   |       016.txt
|   |   |   |   |       017.png
|   |   |   |   |       017.txt
|   |   |   |   |       018.png
|   |   |   |   |       018.txt
|   |   |   |   |       019.png
|   |   |   |   |       019.txt
|   |   |   |   |       020.png
|   |   |   |   |       020.txt
|   |   |   |   |       021.png
|   |   |   |   |       021.txt
|   |   |   |   |       022.png
|   |   |   |   |       022.txt
|   |   |   |   |       023.png
|   |   |   |   |       023.txt
|   |   |   |   |       024.png
|   |   |   |   |       024.txt
|   |   |   |   |       025.png
|   |   |   |   |       025.txt
|   |   |   |   |       summary.json
|   |   |   |   |       
|   |   |   |   +---faulty_imprint
|   |   |   |   |       000.png
|   |   |   |   |       000.txt
|   |   |   |   |       001.png
|   |   |   |   |       001.txt
|   |   |   |   |       002.png
|   |   |   |   |       002.txt
|   |   |   |   |       003.png
|   |   |   |   |       003.txt
|   |   |   |   |       004.png
|   |   |   |   |       004.txt
|   |   |   |   |       005.png
|   |   |   |   |       005.txt
|   |   |   |   |       006.png
|   |   |   |   |       006.txt
|   |   |   |   |       007.png
|   |   |   |   |       007.txt
|   |   |   |   |       008.png
|   |   |   |   |       008.txt
|   |   |   |   |       009.png
|   |   |   |   |       009.txt
|   |   |   |   |       010.png
|   |   |   |   |       010.txt
|   |   |   |   |       011.png
|   |   |   |   |       011.txt
|   |   |   |   |       012.png
|   |   |   |   |       012.txt
|   |   |   |   |       013.png
|   |   |   |   |       013.txt
|   |   |   |   |       014.png
|   |   |   |   |       014.txt
|   |   |   |   |       015.png
|   |   |   |   |       015.txt
|   |   |   |   |       016.png
|   |   |   |   |       016.txt
|   |   |   |   |       017.png
|   |   |   |   |       017.txt
|   |   |   |   |       018.png
|   |   |   |   |       018.txt
|   |   |   |   |       summary.json
|   |   |   |   |       
|   |   |   |   +---good
|   |   |   |   |       000.png
|   |   |   |   |       000.txt
|   |   |   |   |       001.png
|   |   |   |   |       001.txt
|   |   |   |   |       002.png
|   |   |   |   |       002.txt
|   |   |   |   |       003.png
|   |   |   |   |       003.txt
|   |   |   |   |       004.png
|   |   |   |   |       004.txt
|   |   |   |   |       005.png
|   |   |   |   |       005.txt
|   |   |   |   |       006.png
|   |   |   |   |       006.txt
|   |   |   |   |       007.png
|   |   |   |   |       007.txt
|   |   |   |   |       008.png
|   |   |   |   |       008.txt
|   |   |   |   |       009.png
|   |   |   |   |       009.txt
|   |   |   |   |       010.png
|   |   |   |   |       010.txt
|   |   |   |   |       011.png
|   |   |   |   |       011.txt
|   |   |   |   |       012.png
|   |   |   |   |       012.txt
|   |   |   |   |       013.png
|   |   |   |   |       013.txt
|   |   |   |   |       014.png
|   |   |   |   |       014.txt
|   |   |   |   |       015.png
|   |   |   |   |       015.txt
|   |   |   |   |       016.png
|   |   |   |   |       016.txt
|   |   |   |   |       017.png
|   |   |   |   |       017.txt
|   |   |   |   |       018.png
|   |   |   |   |       018.txt
|   |   |   |   |       019.png
|   |   |   |   |       019.txt
|   |   |   |   |       020.png
|   |   |   |   |       020.txt
|   |   |   |   |       021.png
|   |   |   |   |       021.txt
|   |   |   |   |       022.png
|   |   |   |   |       022.txt
|   |   |   |   |       023.png
|   |   |   |   |       023.txt
|   |   |   |   |       024.png
|   |   |   |   |       024.txt
|   |   |   |   |       025.png
|   |   |   |   |       025.txt
|   |   |   |   |       summary.json
|   |   |   |   |       
|   |   |   |   +---pill_type
|   |   |   |   |       000.png
|   |   |   |   |       000.txt
|   |   |   |   |       001.png
|   |   |   |   |       001.txt
|   |   |   |   |       002.png
|   |   |   |   |       002.txt
|   |   |   |   |       003.png
|   |   |   |   |       003.txt
|   |   |   |   |       004.png
|   |   |   |   |       004.txt
|   |   |   |   |       005.png
|   |   |   |   |       005.txt
|   |   |   |   |       006.png
|   |   |   |   |       006.txt
|   |   |   |   |       007.png
|   |   |   |   |       007.txt
|   |   |   |   |       008.png
|   |   |   |   |       008.txt
|   |   |   |   |       summary.json
|   |   |   |   |       
|   |   |   |   \---scratch
|   |   |   |           000.png
|   |   |   |           000.txt
|   |   |   |           001.png
|   |   |   |           001.txt
|   |   |   |           002.png
|   |   |   |           002.txt
|   |   |   |           003.png
|   |   |   |           003.txt
|   |   |   |           004.png
|   |   |   |           004.txt
|   |   |   |           005.png
|   |   |   |           005.txt
|   |   |   |           006.png
|   |   |   |           006.txt
|   |   |   |           007.png
|   |   |   |           007.txt
|   |   |   |           008.png
|   |   |   |           008.txt
|   |   |   |           009.png
|   |   |   |           009.txt
|   |   |   |           010.png
|   |   |   |           010.txt
|   |   |   |           011.png
|   |   |   |           011.txt
|   |   |   |           012.png
|   |   |   |           012.txt
|   |   |   |           013.png
|   |   |   |           013.txt
|   |   |   |           014.png
|   |   |   |           014.txt
|   |   |   |           015.png
|   |   |   |           015.txt
|   |   |   |           016.png
|   |   |   |           016.txt
|   |   |   |           017.png
|   |   |   |           017.txt
|   |   |   |           018.png
|   |   |   |           018.txt
|   |   |   |           019.png
|   |   |   |           019.txt
|   |   |   |           020.png
|   |   |   |           020.txt
|   |   |   |           021.png
|   |   |   |           021.txt
|   |   |   |           022.png
|   |   |   |           022.txt
|   |   |   |           023.png
|   |   |   |           023.txt
|   |   |   |           summary.json
|   |   |   |           
|   |   |   \---train
|   |   |       \---good
|   |   |               000.png
|   |   |               000.txt
|   |   |               001.png
|   |   |               001.txt
|   |   |               002.png
|   |   |               002.txt
|   |   |               003.png
|   |   |               003.txt
|   |   |               004.png
|   |   |               004.txt
|   |   |               005.png
|   |   |               005.txt
|   |   |               006.png
|   |   |               006.txt
|   |   |               007.png
|   |   |               007.txt
|   |   |               008.png
|   |   |               008.txt
|   |   |               009.png
|   |   |               009.txt
|   |   |               010.png
|   |   |               010.txt
|   |   |               011.png
|   |   |               011.txt
|   |   |               012.png
|   |   |               012.txt
|   |   |               013.png
|   |   |               013.txt
|   |   |               014.png
|   |   |               014.txt
|   |   |               015.png
|   |   |               015.txt
|   |   |               016.png
|   |   |               016.txt
|   |   |               017.png
|   |   |               017.txt
|   |   |               018.png
|   |   |               018.txt
|   |   |               019.png
|   |   |               019.txt
|   |   |               020.png
|   |   |               020.txt
|   |   |               021.png
|   |   |               021.txt
|   |   |               022.png
|   |   |               022.txt
|   |   |               023.png
|   |   |               023.txt
|   |   |               024.png
|   |   |               024.txt
|   |   |               025.png
|   |   |               025.txt
|   |   |               026.png
|   |   |               026.txt
|   |   |               027.png
|   |   |               027.txt
|   |   |               028.png
|   |   |               028.txt
|   |   |               029.png
|   |   |               029.txt
|   |   |               030.png
|   |   |               030.txt
|   |   |               031.png
|   |   |               031.txt
|   |   |               032.png
|   |   |               032.txt
|   |   |               033.png
|   |   |               033.txt
|   |   |               034.png
|   |   |               034.txt
|   |   |               035.png
|   |   |               035.txt
|   |   |               036.png
|   |   |               036.txt
|   |   |               037.png
|   |   |               037.txt
|   |   |               038.png
|   |   |               038.txt
|   |   |               039.png
|   |   |               039.txt
|   |   |               040.png
|   |   |               040.txt
|   |   |               041.png
|   |   |               041.txt
|   |   |               042.png
|   |   |               042.txt
|   |   |               043.png
|   |   |               043.txt
|   |   |               044.png
|   |   |               044.txt
|   |   |               045.png
|   |   |               045.txt
|   |   |               046.png
|   |   |               046.txt
|   |   |               047.png
|   |   |               047.txt
|   |   |               048.png
|   |   |               048.txt
|   |   |               049.png
|   |   |               049.txt
|   |   |               050.png
|   |   |               050.txt
|   |   |               051.png
|   |   |               051.txt
|   |   |               052.png
|   |   |               052.txt
|   |   |               053.png
|   |   |               053.txt
|   |   |               054.png
|   |   |               054.txt
|   |   |               055.png
|   |   |               055.txt
|   |   |               056.png
|   |   |               056.txt
|   |   |               057.png
|   |   |               057.txt
|   |   |               058.png
|   |   |               058.txt
|   |   |               059.png
|   |   |               059.txt
|   |   |               060.png
|   |   |               060.txt
|   |   |               061.png
|   |   |               061.txt
|   |   |               062.png
|   |   |               062.txt
|   |   |               063.png
|   |   |               063.txt
|   |   |               064.png
|   |   |               064.txt
|   |   |               065.png
|   |   |               065.txt
|   |   |               066.png
|   |   |               066.txt
|   |   |               067.png
|   |   |               067.txt
|   |   |               068.png
|   |   |               068.txt
|   |   |               069.png
|   |   |               069.txt
|   |   |               070.png
|   |   |               070.txt
|   |   |               071.png
|   |   |               071.txt
|   |   |               072.png
|   |   |               072.txt
|   |   |               073.png
|   |   |               073.txt
|   |   |               074.png
|   |   |               074.txt
|   |   |               075.png
|   |   |               075.txt
|   |   |               076.png
|   |   |               076.txt
|   |   |               077.png
|   |   |               077.txt
|   |   |               078.png
|   |   |               078.txt
|   |   |               079.png
|   |   |               079.txt
|   |   |               080.png
|   |   |               080.txt
|   |   |               081.png
|   |   |               081.txt
|   |   |               082.png
|   |   |               082.txt
|   |   |               083.png
|   |   |               083.txt
|   |   |               084.png
|   |   |               084.txt
|   |   |               085.png
|   |   |               085.txt
|   |   |               086.png
|   |   |               086.txt
|   |   |               087.png
|   |   |               087.txt
|   |   |               088.png
|   |   |               088.txt
|   |   |               089.png
|   |   |               089.txt
|   |   |               090.png
|   |   |               090.txt
|   |   |               091.png
|   |   |               091.txt
|   |   |               092.png
|   |   |               092.txt
|   |   |               093.png
|   |   |               093.txt
|   |   |               094.png
|   |   |               094.txt
|   |   |               095.png
|   |   |               095.txt
|   |   |               096.png
|   |   |               096.txt
|   |   |               097.png
|   |   |               097.txt
|   |   |               098.png
|   |   |               098.txt
|   |   |               099.png
|   |   |               099.txt
|   |   |               100.png
|   |   |               100.txt
|   |   |               101.png
|   |   |               101.txt
|   |   |               102.png
|   |   |               102.txt
|   |   |               103.png
|   |   |               103.txt
|   |   |               104.png
|   |   |               104.txt
|   |   |               105.png
|   |   |               105.txt
|   |   |               106.png
|   |   |               106.txt
|   |   |               107.png
|   |   |               107.txt
|   |   |               108.png
|   |   |               108.txt
|   |   |               109.png
|   |   |               109.txt
|   |   |               110.png
|   |   |               110.txt
|   |   |               111.png
|   |   |               111.txt
|   |   |               112.png
|   |   |               112.txt
|   |   |               113.png
|   |   |               113.txt
|   |   |               114.png
|   |   |               114.txt
|   |   |               115.png
|   |   |               115.txt
|   |   |               116.png
|   |   |               116.txt
|   |   |               117.png
|   |   |               117.txt
|   |   |               118.png
|   |   |               118.txt
|   |   |               119.png
|   |   |               119.txt
|   |   |               120.png
|   |   |               120.txt
|   |   |               121.png
|   |   |               121.txt
|   |   |               122.png
|   |   |               122.txt
|   |   |               123.png
|   |   |               123.txt
|   |   |               124.png
|   |   |               124.txt
|   |   |               125.png
|   |   |               125.txt
|   |   |               126.png
|   |   |               126.txt
|   |   |               127.png
|   |   |               127.txt
|   |   |               128.png
|   |   |               128.txt
|   |   |               129.png
|   |   |               129.txt
|   |   |               130.png
|   |   |               130.txt
|   |   |               131.png
|   |   |               131.txt
|   |   |               132.png
|   |   |               132.txt
|   |   |               133.png
|   |   |               133.txt
|   |   |               134.png
|   |   |               134.txt
|   |   |               135.png
|   |   |               135.txt
|   |   |               136.png
|   |   |               136.txt
|   |   |               137.png
|   |   |               137.txt
|   |   |               138.png
|   |   |               138.txt
|   |   |               139.png
|   |   |               139.txt
|   |   |               140.png
|   |   |               140.txt
|   |   |               141.png
|   |   |               141.txt
|   |   |               142.png
|   |   |               142.txt
|   |   |               143.png
|   |   |               143.txt
|   |   |               144.png
|   |   |               144.txt
|   |   |               145.png
|   |   |               145.txt
|   |   |               146.png
|   |   |               146.txt
|   |   |               147.png
|   |   |               147.txt
|   |   |               148.png
|   |   |               148.txt
|   |   |               149.png
|   |   |               149.txt
|   |   |               150.png
|   |   |               150.txt
|   |   |               151.png
|   |   |               151.txt
|   |   |               152.png
|   |   |               152.txt
|   |   |               153.png
|   |   |               153.txt
|   |   |               154.png
|   |   |               154.txt
|   |   |               155.png
|   |   |               155.txt
|   |   |               156.png
|   |   |               156.txt
|   |   |               157.png
|   |   |               157.txt
|   |   |               158.png
|   |   |               158.txt
|   |   |               159.png
|   |   |               159.txt
|   |   |               160.png
|   |   |               160.txt
|   |   |               161.png
|   |   |               161.txt
|   |   |               162.png
|   |   |               162.txt
|   |   |               163.png
|   |   |               163.txt
|   |   |               164.png
|   |   |               164.txt
|   |   |               165.png
|   |   |               165.txt
|   |   |               166.png
|   |   |               166.txt
|   |   |               167.png
|   |   |               167.txt
|   |   |               168.png
|   |   |               168.txt
|   |   |               169.png
|   |   |               169.txt
|   |   |               170.png
|   |   |               170.txt
|   |   |               171.png
|   |   |               171.txt
|   |   |               172.png
|   |   |               172.txt
|   |   |               173.png
|   |   |               173.txt
|   |   |               174.png
|   |   |               174.txt
|   |   |               175.png
|   |   |               175.txt
|   |   |               176.png
|   |   |               176.txt
|   |   |               177.png
|   |   |               177.txt
|   |   |               178.png
|   |   |               178.txt
|   |   |               179.png
|   |   |               179.txt
|   |   |               180.png
|   |   |               180.txt
|   |   |               181.png
|   |   |               181.txt
|   |   |               182.png
|   |   |               182.txt
|   |   |               183.png
|   |   |               183.txt
|   |   |               184.png
|   |   |               184.txt
|   |   |               185.png
|   |   |               185.txt
|   |   |               186.png
|   |   |               186.txt
|   |   |               187.png
|   |   |               187.txt
|   |   |               188.png
|   |   |               188.txt
|   |   |               189.png
|   |   |               189.txt
|   |   |               190.png
|   |   |               190.txt
|   |   |               191.png
|   |   |               191.txt
|   |   |               192.png
|   |   |               192.txt
|   |   |               193.png
|   |   |               193.txt
|   |   |               194.png
|   |   |               194.txt
|   |   |               195.png
|   |   |               195.txt
|   |   |               196.png
|   |   |               196.txt
|   |   |               197.png
|   |   |               197.txt
|   |   |               198.png
|   |   |               198.txt
|   |   |               199.png
|   |   |               199.txt
|   |   |               200.png
|   |   |               200.txt
|   |   |               201.png
|   |   |               201.txt
|   |   |               202.png
|   |   |               202.txt
|   |   |               203.png
|   |   |               203.txt
|   |   |               204.png
|   |   |               204.txt
|   |   |               205.png
|   |   |               205.txt
|   |   |               206.png
|   |   |               206.txt
|   |   |               207.png
|   |   |               207.txt
|   |   |               208.png
|   |   |               208.txt
|   |   |               209.png
|   |   |               209.txt
|   |   |               210.png
|   |   |               210.txt
|   |   |               211.png
|   |   |               211.txt
|   |   |               212.png
|   |   |               212.txt
|   |   |               213.png
|   |   |               213.txt
|   |   |               214.png
|   |   |               214.txt
|   |   |               215.png
|   |   |               215.txt
|   |   |               216.png
|   |   |               216.txt
|   |   |               217.png
|   |   |               217.txt
|   |   |               218.png
|   |   |               218.txt
|   |   |               219.png
|   |   |               219.txt
|   |   |               220.png
|   |   |               220.txt
|   |   |               221.png
|   |   |               221.txt
|   |   |               222.png
|   |   |               222.txt
|   |   |               223.png
|   |   |               223.txt
|   |   |               224.png
|   |   |               224.txt
|   |   |               225.png
|   |   |               225.txt
|   |   |               226.png
|   |   |               226.txt
|   |   |               227.png
|   |   |               227.txt
|   |   |               228.png
|   |   |               228.txt
|   |   |               229.png
|   |   |               229.txt
|   |   |               230.png
|   |   |               230.txt
|   |   |               231.png
|   |   |               231.txt
|   |   |               232.png
|   |   |               232.txt
|   |   |               233.png
|   |   |               233.txt
|   |   |               234.png
|   |   |               234.txt
|   |   |               235.png
|   |   |               235.txt
|   |   |               236.png
|   |   |               236.txt
|   |   |               237.png
|   |   |               237.txt
|   |   |               238.png
|   |   |               238.txt
|   |   |               239.png
|   |   |               239.txt
|   |   |               240.png
|   |   |               240.txt
|   |   |               241.png
|   |   |               241.txt
|   |   |               242.png
|   |   |               242.txt
|   |   |               243.png
|   |   |               243.txt
|   |   |               244.png
|   |   |               244.txt
|   |   |               245.png
|   |   |               245.txt
|   |   |               246.png
|   |   |               246.txt
|   |   |               247.png
|   |   |               247.txt
|   |   |               248.png
|   |   |               248.txt
|   |   |               249.png
|   |   |               249.txt
|   |   |               250.png
|   |   |               250.txt
|   |   |               251.png
|   |   |               251.txt
|   |   |               252.png
|   |   |               252.txt
|   |   |               253.png
|   |   |               253.txt
|   |   |               254.png
|   |   |               254.txt
|   |   |               255.png
|   |   |               255.txt
|   |   |               256.png
|   |   |               256.txt
|   |   |               257.png
|   |   |               257.txt
|   |   |               258.png
|   |   |               258.txt
|   |   |               259.png
|   |   |               259.txt
|   |   |               260.png
|   |   |               260.txt
|   |   |               261.png
|   |   |               261.txt
|   |   |               262.png
|   |   |               262.txt
|   |   |               263.png
|   |   |               263.txt
|   |   |               264.png
|   |   |               264.txt
|   |   |               265.png
|   |   |               265.txt
|   |   |               266.png
|   |   |               266.txt
|   |   |               summary.json
|   |   |               
|   |   +---screw
|   |   |   |   license.txt
|   |   |   |   normal_captions_index.json
|   |   |   |   readme.txt
|   |   |   |   
|   |   |   +---ground_truth
|   |   |   |   +---manipulated_front
|   |   |   |   |       000_mask.png
|   |   |   |   |       001_mask.png
|   |   |   |   |       002_mask.png
|   |   |   |   |       003_mask.png
|   |   |   |   |       004_mask.png
|   |   |   |   |       005_mask.png
|   |   |   |   |       006_mask.png
|   |   |   |   |       007_mask.png
|   |   |   |   |       008_mask.png
|   |   |   |   |       009_mask.png
|   |   |   |   |       010_mask.png
|   |   |   |   |       011_mask.png
|   |   |   |   |       012_mask.png
|   |   |   |   |       013_mask.png
|   |   |   |   |       014_mask.png
|   |   |   |   |       015_mask.png
|   |   |   |   |       016_mask.png
|   |   |   |   |       017_mask.png
|   |   |   |   |       018_mask.png
|   |   |   |   |       019_mask.png
|   |   |   |   |       020_mask.png
|   |   |   |   |       021_mask.png
|   |   |   |   |       022_mask.png
|   |   |   |   |       023_mask.png
|   |   |   |   |       
|   |   |   |   +---scratch_head
|   |   |   |   |       000_mask.png
|   |   |   |   |       001_mask.png
|   |   |   |   |       002_mask.png
|   |   |   |   |       003_mask.png
|   |   |   |   |       004_mask.png
|   |   |   |   |       005_mask.png
|   |   |   |   |       006_mask.png
|   |   |   |   |       007_mask.png
|   |   |   |   |       008_mask.png
|   |   |   |   |       009_mask.png
|   |   |   |   |       010_mask.png
|   |   |   |   |       011_mask.png
|   |   |   |   |       012_mask.png
|   |   |   |   |       013_mask.png
|   |   |   |   |       014_mask.png
|   |   |   |   |       015_mask.png
|   |   |   |   |       016_mask.png
|   |   |   |   |       017_mask.png
|   |   |   |   |       018_mask.png
|   |   |   |   |       019_mask.png
|   |   |   |   |       020_mask.png
|   |   |   |   |       021_mask.png
|   |   |   |   |       022_mask.png
|   |   |   |   |       023_mask.png
|   |   |   |   |       
|   |   |   |   +---scratch_neck
|   |   |   |   |       000_mask.png
|   |   |   |   |       001_mask.png
|   |   |   |   |       002_mask.png
|   |   |   |   |       003_mask.png
|   |   |   |   |       004_mask.png
|   |   |   |   |       005_mask.png
|   |   |   |   |       006_mask.png
|   |   |   |   |       007_mask.png
|   |   |   |   |       008_mask.png
|   |   |   |   |       009_mask.png
|   |   |   |   |       010_mask.png
|   |   |   |   |       011_mask.png
|   |   |   |   |       012_mask.png
|   |   |   |   |       013_mask.png
|   |   |   |   |       014_mask.png
|   |   |   |   |       015_mask.png
|   |   |   |   |       016_mask.png
|   |   |   |   |       017_mask.png
|   |   |   |   |       018_mask.png
|   |   |   |   |       019_mask.png
|   |   |   |   |       020_mask.png
|   |   |   |   |       021_mask.png
|   |   |   |   |       022_mask.png
|   |   |   |   |       023_mask.png
|   |   |   |   |       024_mask.png
|   |   |   |   |       
|   |   |   |   +---thread_side
|   |   |   |   |       000_mask.png
|   |   |   |   |       001_mask.png
|   |   |   |   |       002_mask.png
|   |   |   |   |       003_mask.png
|   |   |   |   |       004_mask.png
|   |   |   |   |       005_mask.png
|   |   |   |   |       006_mask.png
|   |   |   |   |       007_mask.png
|   |   |   |   |       008_mask.png
|   |   |   |   |       009_mask.png
|   |   |   |   |       010_mask.png
|   |   |   |   |       011_mask.png
|   |   |   |   |       012_mask.png
|   |   |   |   |       013_mask.png
|   |   |   |   |       014_mask.png
|   |   |   |   |       015_mask.png
|   |   |   |   |       016_mask.png
|   |   |   |   |       017_mask.png
|   |   |   |   |       018_mask.png
|   |   |   |   |       019_mask.png
|   |   |   |   |       020_mask.png
|   |   |   |   |       021_mask.png
|   |   |   |   |       022_mask.png
|   |   |   |   |       
|   |   |   |   \---thread_top
|   |   |   |           000_mask.png
|   |   |   |           001_mask.png
|   |   |   |           002_mask.png
|   |   |   |           003_mask.png
|   |   |   |           004_mask.png
|   |   |   |           005_mask.png
|   |   |   |           006_mask.png
|   |   |   |           007_mask.png
|   |   |   |           008_mask.png
|   |   |   |           009_mask.png
|   |   |   |           010_mask.png
|   |   |   |           011_mask.png
|   |   |   |           012_mask.png
|   |   |   |           013_mask.png
|   |   |   |           014_mask.png
|   |   |   |           015_mask.png
|   |   |   |           016_mask.png
|   |   |   |           017_mask.png
|   |   |   |           018_mask.png
|   |   |   |           019_mask.png
|   |   |   |           020_mask.png
|   |   |   |           021_mask.png
|   |   |   |           022_mask.png
|   |   |   |           
|   |   |   +---test
|   |   |   |   +---good
|   |   |   |   |       000.png
|   |   |   |   |       000.txt
|   |   |   |   |       001.png
|   |   |   |   |       001.txt
|   |   |   |   |       002.png
|   |   |   |   |       002.txt
|   |   |   |   |       003.png
|   |   |   |   |       003.txt
|   |   |   |   |       004.png
|   |   |   |   |       004.txt
|   |   |   |   |       005.png
|   |   |   |   |       005.txt
|   |   |   |   |       006.png
|   |   |   |   |       006.txt
|   |   |   |   |       007.png
|   |   |   |   |       007.txt
|   |   |   |   |       008.png
|   |   |   |   |       008.txt
|   |   |   |   |       009.png
|   |   |   |   |       009.txt
|   |   |   |   |       010.png
|   |   |   |   |       010.txt
|   |   |   |   |       011.png
|   |   |   |   |       011.txt
|   |   |   |   |       012.png
|   |   |   |   |       012.txt
|   |   |   |   |       013.png
|   |   |   |   |       013.txt
|   |   |   |   |       014.png
|   |   |   |   |       014.txt
|   |   |   |   |       015.png
|   |   |   |   |       015.txt
|   |   |   |   |       016.png
|   |   |   |   |       016.txt
|   |   |   |   |       017.png
|   |   |   |   |       017.txt
|   |   |   |   |       018.png
|   |   |   |   |       018.txt
|   |   |   |   |       019.png
|   |   |   |   |       019.txt
|   |   |   |   |       020.png
|   |   |   |   |       020.txt
|   |   |   |   |       021.png
|   |   |   |   |       021.txt
|   |   |   |   |       022.png
|   |   |   |   |       022.txt
|   |   |   |   |       023.png
|   |   |   |   |       023.txt
|   |   |   |   |       024.png
|   |   |   |   |       024.txt
|   |   |   |   |       025.png
|   |   |   |   |       025.txt
|   |   |   |   |       026.png
|   |   |   |   |       026.txt
|   |   |   |   |       027.png
|   |   |   |   |       027.txt
|   |   |   |   |       028.png
|   |   |   |   |       028.txt
|   |   |   |   |       029.png
|   |   |   |   |       029.txt
|   |   |   |   |       030.png
|   |   |   |   |       030.txt
|   |   |   |   |       031.png
|   |   |   |   |       031.txt
|   |   |   |   |       032.png
|   |   |   |   |       032.txt
|   |   |   |   |       033.png
|   |   |   |   |       033.txt
|   |   |   |   |       034.png
|   |   |   |   |       034.txt
|   |   |   |   |       035.png
|   |   |   |   |       035.txt
|   |   |   |   |       036.png
|   |   |   |   |       036.txt
|   |   |   |   |       037.png
|   |   |   |   |       037.txt
|   |   |   |   |       038.png
|   |   |   |   |       038.txt
|   |   |   |   |       039.png
|   |   |   |   |       039.txt
|   |   |   |   |       040.png
|   |   |   |   |       040.txt
|   |   |   |   |       summary.json
|   |   |   |   |       
|   |   |   |   +---manipulated_front
|   |   |   |   |       000.png
|   |   |   |   |       000.txt
|   |   |   |   |       001.png
|   |   |   |   |       001.txt
|   |   |   |   |       002.png
|   |   |   |   |       002.txt
|   |   |   |   |       003.png
|   |   |   |   |       003.txt
|   |   |   |   |       004.png
|   |   |   |   |       004.txt
|   |   |   |   |       005.png
|   |   |   |   |       005.txt
|   |   |   |   |       006.png
|   |   |   |   |       006.txt
|   |   |   |   |       007.png
|   |   |   |   |       007.txt
|   |   |   |   |       008.png
|   |   |   |   |       008.txt
|   |   |   |   |       009.png
|   |   |   |   |       009.txt
|   |   |   |   |       010.png
|   |   |   |   |       010.txt
|   |   |   |   |       011.png
|   |   |   |   |       011.txt
|   |   |   |   |       012.png
|   |   |   |   |       012.txt
|   |   |   |   |       013.png
|   |   |   |   |       013.txt
|   |   |   |   |       014.png
|   |   |   |   |       014.txt
|   |   |   |   |       015.png
|   |   |   |   |       015.txt
|   |   |   |   |       016.png
|   |   |   |   |       016.txt
|   |   |   |   |       017.png
|   |   |   |   |       017.txt
|   |   |   |   |       018.png
|   |   |   |   |       018.txt
|   |   |   |   |       019.png
|   |   |   |   |       019.txt
|   |   |   |   |       020.png
|   |   |   |   |       020.txt
|   |   |   |   |       021.png
|   |   |   |   |       021.txt
|   |   |   |   |       022.png
|   |   |   |   |       022.txt
|   |   |   |   |       023.png
|   |   |   |   |       023.txt
|   |   |   |   |       summary.json
|   |   |   |   |       
|   |   |   |   +---scratch_head
|   |   |   |   |       000.png
|   |   |   |   |       000.txt
|   |   |   |   |       001.png
|   |   |   |   |       001.txt
|   |   |   |   |       002.png
|   |   |   |   |       002.txt
|   |   |   |   |       003.png
|   |   |   |   |       003.txt
|   |   |   |   |       004.png
|   |   |   |   |       004.txt
|   |   |   |   |       005.png
|   |   |   |   |       005.txt
|   |   |   |   |       006.png
|   |   |   |   |       006.txt
|   |   |   |   |       007.png
|   |   |   |   |       007.txt
|   |   |   |   |       008.png
|   |   |   |   |       008.txt
|   |   |   |   |       009.png
|   |   |   |   |       009.txt
|   |   |   |   |       010.png
|   |   |   |   |       010.txt
|   |   |   |   |       011.png
|   |   |   |   |       011.txt
|   |   |   |   |       012.png
|   |   |   |   |       012.txt
|   |   |   |   |       013.png
|   |   |   |   |       013.txt
|   |   |   |   |       014.png
|   |   |   |   |       014.txt
|   |   |   |   |       015.png
|   |   |   |   |       015.txt
|   |   |   |   |       016.png
|   |   |   |   |       016.txt
|   |   |   |   |       017.png
|   |   |   |   |       017.txt
|   |   |   |   |       018.png
|   |   |   |   |       018.txt
|   |   |   |   |       019.png
|   |   |   |   |       019.txt
|   |   |   |   |       020.png
|   |   |   |   |       020.txt
|   |   |   |   |       021.png
|   |   |   |   |       021.txt
|   |   |   |   |       022.png
|   |   |   |   |       022.txt
|   |   |   |   |       023.png
|   |   |   |   |       023.txt
|   |   |   |   |       summary.json
|   |   |   |   |       
|   |   |   |   +---scratch_neck
|   |   |   |   |       000.png
|   |   |   |   |       000.txt
|   |   |   |   |       001.png
|   |   |   |   |       001.txt
|   |   |   |   |       002.png
|   |   |   |   |       002.txt
|   |   |   |   |       003.png
|   |   |   |   |       003.txt
|   |   |   |   |       004.png
|   |   |   |   |       004.txt
|   |   |   |   |       005.png
|   |   |   |   |       005.txt
|   |   |   |   |       006.png
|   |   |   |   |       006.txt
|   |   |   |   |       007.png
|   |   |   |   |       007.txt
|   |   |   |   |       008.png
|   |   |   |   |       008.txt
|   |   |   |   |       009.png
|   |   |   |   |       009.txt
|   |   |   |   |       010.png
|   |   |   |   |       010.txt
|   |   |   |   |       011.png
|   |   |   |   |       011.txt
|   |   |   |   |       012.png
|   |   |   |   |       012.txt
|   |   |   |   |       013.png
|   |   |   |   |       013.txt
|   |   |   |   |       014.png
|   |   |   |   |       014.txt
|   |   |   |   |       015.png
|   |   |   |   |       015.txt
|   |   |   |   |       016.png
|   |   |   |   |       016.txt
|   |   |   |   |       017.png
|   |   |   |   |       017.txt
|   |   |   |   |       018.png
|   |   |   |   |       018.txt
|   |   |   |   |       019.png
|   |   |   |   |       019.txt
|   |   |   |   |       020.png
|   |   |   |   |       020.txt
|   |   |   |   |       021.png
|   |   |   |   |       021.txt
|   |   |   |   |       022.png
|   |   |   |   |       022.txt
|   |   |   |   |       023.png
|   |   |   |   |       023.txt
|   |   |   |   |       024.png
|   |   |   |   |       024.txt
|   |   |   |   |       summary.json
|   |   |   |   |       
|   |   |   |   +---thread_side
|   |   |   |   |       000.png
|   |   |   |   |       000.txt
|   |   |   |   |       001.png
|   |   |   |   |       001.txt
|   |   |   |   |       002.png
|   |   |   |   |       002.txt
|   |   |   |   |       003.png
|   |   |   |   |       003.txt
|   |   |   |   |       004.png
|   |   |   |   |       004.txt
|   |   |   |   |       005.png
|   |   |   |   |       005.txt
|   |   |   |   |       006.png
|   |   |   |   |       006.txt
|   |   |   |   |       007.png
|   |   |   |   |       007.txt
|   |   |   |   |       008.png
|   |   |   |   |       008.txt
|   |   |   |   |       009.png
|   |   |   |   |       009.txt
|   |   |   |   |       010.png
|   |   |   |   |       010.txt
|   |   |   |   |       011.png
|   |   |   |   |       011.txt
|   |   |   |   |       012.png
|   |   |   |   |       012.txt
|   |   |   |   |       013.png
|   |   |   |   |       013.txt
|   |   |   |   |       014.png
|   |   |   |   |       014.txt
|   |   |   |   |       015.png
|   |   |   |   |       015.txt
|   |   |   |   |       016.png
|   |   |   |   |       016.txt
|   |   |   |   |       017.png
|   |   |   |   |       017.txt
|   |   |   |   |       018.png
|   |   |   |   |       018.txt
|   |   |   |   |       019.png
|   |   |   |   |       019.txt
|   |   |   |   |       020.png
|   |   |   |   |       020.txt
|   |   |   |   |       021.png
|   |   |   |   |       021.txt
|   |   |   |   |       022.png
|   |   |   |   |       022.txt
|   |   |   |   |       summary.json
|   |   |   |   |       
|   |   |   |   \---thread_top
|   |   |   |           000.png
|   |   |   |           000.txt
|   |   |   |           001.png
|   |   |   |           001.txt
|   |   |   |           002.png
|   |   |   |           002.txt
|   |   |   |           003.png
|   |   |   |           003.txt
|   |   |   |           004.png
|   |   |   |           004.txt
|   |   |   |           005.png
|   |   |   |           005.txt
|   |   |   |           006.png
|   |   |   |           006.txt
|   |   |   |           007.png
|   |   |   |           007.txt
|   |   |   |           008.png
|   |   |   |           008.txt
|   |   |   |           009.png
|   |   |   |           009.txt
|   |   |   |           010.png
|   |   |   |           010.txt
|   |   |   |           011.png
|   |   |   |           011.txt
|   |   |   |           012.png
|   |   |   |           012.txt
|   |   |   |           013.png
|   |   |   |           013.txt
|   |   |   |           014.png
|   |   |   |           014.txt
|   |   |   |           015.png
|   |   |   |           015.txt
|   |   |   |           016.png
|   |   |   |           016.txt
|   |   |   |           017.png
|   |   |   |           017.txt
|   |   |   |           018.png
|   |   |   |           018.txt
|   |   |   |           019.png
|   |   |   |           019.txt
|   |   |   |           020.png
|   |   |   |           020.txt
|   |   |   |           021.png
|   |   |   |           021.txt
|   |   |   |           022.png
|   |   |   |           022.txt
|   |   |   |           summary.json
|   |   |   |           
|   |   |   \---train
|   |   |       \---good
|   |   |               000.png
|   |   |               000.txt
|   |   |               001.png
|   |   |               001.txt
|   |   |               002.png
|   |   |               002.txt
|   |   |               003.png
|   |   |               003.txt
|   |   |               004.png
|   |   |               004.txt
|   |   |               005.png
|   |   |               005.txt
|   |   |               006.png
|   |   |               006.txt
|   |   |               007.png
|   |   |               007.txt
|   |   |               008.png
|   |   |               008.txt
|   |   |               009.png
|   |   |               009.txt
|   |   |               010.png
|   |   |               010.txt
|   |   |               011.png
|   |   |               011.txt
|   |   |               012.png
|   |   |               012.txt
|   |   |               013.png
|   |   |               013.txt
|   |   |               014.png
|   |   |               014.txt
|   |   |               015.png
|   |   |               015.txt
|   |   |               016.png
|   |   |               016.txt
|   |   |               017.png
|   |   |               017.txt
|   |   |               018.png
|   |   |               018.txt
|   |   |               019.png
|   |   |               019.txt
|   |   |               020.png
|   |   |               020.txt
|   |   |               021.png
|   |   |               021.txt
|   |   |               022.png
|   |   |               022.txt
|   |   |               023.png
|   |   |               023.txt
|   |   |               024.png
|   |   |               024.txt
|   |   |               025.png
|   |   |               025.txt
|   |   |               026.png
|   |   |               026.txt
|   |   |               027.png
|   |   |               027.txt
|   |   |               028.png
|   |   |               028.txt
|   |   |               029.png
|   |   |               029.txt
|   |   |               030.png
|   |   |               030.txt
|   |   |               031.png
|   |   |               031.txt
|   |   |               032.png
|   |   |               032.txt
|   |   |               033.png
|   |   |               033.txt
|   |   |               034.png
|   |   |               034.txt
|   |   |               035.png
|   |   |               035.txt
|   |   |               036.png
|   |   |               036.txt
|   |   |               037.png
|   |   |               037.txt
|   |   |               038.png
|   |   |               038.txt
|   |   |               039.png
|   |   |               039.txt
|   |   |               040.png
|   |   |               040.txt
|   |   |               041.png
|   |   |               041.txt
|   |   |               042.png
|   |   |               042.txt
|   |   |               043.png
|   |   |               043.txt
|   |   |               044.png
|   |   |               044.txt
|   |   |               045.png
|   |   |               045.txt
|   |   |               046.png
|   |   |               046.txt
|   |   |               047.png
|   |   |               047.txt
|   |   |               048.png
|   |   |               048.txt
|   |   |               049.png
|   |   |               049.txt
|   |   |               050.png
|   |   |               050.txt
|   |   |               051.png
|   |   |               051.txt
|   |   |               052.png
|   |   |               052.txt
|   |   |               053.png
|   |   |               053.txt
|   |   |               054.png
|   |   |               054.txt
|   |   |               055.png
|   |   |               055.txt
|   |   |               056.png
|   |   |               056.txt
|   |   |               057.png
|   |   |               057.txt
|   |   |               058.png
|   |   |               058.txt
|   |   |               059.png
|   |   |               059.txt
|   |   |               060.png
|   |   |               060.txt
|   |   |               061.png
|   |   |               061.txt
|   |   |               062.png
|   |   |               062.txt
|   |   |               063.png
|   |   |               063.txt
|   |   |               064.png
|   |   |               064.txt
|   |   |               065.png
|   |   |               065.txt
|   |   |               066.png
|   |   |               066.txt
|   |   |               067.png
|   |   |               067.txt
|   |   |               068.png
|   |   |               068.txt
|   |   |               069.png
|   |   |               069.txt
|   |   |               070.png
|   |   |               070.txt
|   |   |               071.png
|   |   |               071.txt
|   |   |               072.png
|   |   |               072.txt
|   |   |               073.png
|   |   |               073.txt
|   |   |               074.png
|   |   |               074.txt
|   |   |               075.png
|   |   |               075.txt
|   |   |               076.png
|   |   |               076.txt
|   |   |               077.png
|   |   |               077.txt
|   |   |               078.png
|   |   |               078.txt
|   |   |               079.png
|   |   |               079.txt
|   |   |               080.png
|   |   |               080.txt
|   |   |               081.png
|   |   |               081.txt
|   |   |               082.png
|   |   |               082.txt
|   |   |               083.png
|   |   |               083.txt
|   |   |               084.png
|   |   |               084.txt
|   |   |               085.png
|   |   |               085.txt
|   |   |               086.png
|   |   |               086.txt
|   |   |               087.png
|   |   |               087.txt
|   |   |               088.png
|   |   |               088.txt
|   |   |               089.png
|   |   |               089.txt
|   |   |               090.png
|   |   |               090.txt
|   |   |               091.png
|   |   |               091.txt
|   |   |               092.png
|   |   |               092.txt
|   |   |               093.png
|   |   |               093.txt
|   |   |               094.png
|   |   |               094.txt
|   |   |               095.png
|   |   |               095.txt
|   |   |               096.png
|   |   |               096.txt
|   |   |               097.png
|   |   |               097.txt
|   |   |               098.png
|   |   |               098.txt
|   |   |               099.png
|   |   |               099.txt
|   |   |               100.png
|   |   |               100.txt
|   |   |               101.png
|   |   |               101.txt
|   |   |               102.png
|   |   |               102.txt
|   |   |               103.png
|   |   |               103.txt
|   |   |               104.png
|   |   |               104.txt
|   |   |               105.png
|   |   |               105.txt
|   |   |               106.png
|   |   |               106.txt
|   |   |               107.png
|   |   |               107.txt
|   |   |               108.png
|   |   |               108.txt
|   |   |               109.png
|   |   |               109.txt
|   |   |               110.png
|   |   |               110.txt
|   |   |               111.png
|   |   |               111.txt
|   |   |               112.png
|   |   |               112.txt
|   |   |               113.png
|   |   |               113.txt
|   |   |               114.png
|   |   |               114.txt
|   |   |               115.png
|   |   |               115.txt
|   |   |               116.png
|   |   |               116.txt
|   |   |               117.png
|   |   |               117.txt
|   |   |               118.png
|   |   |               118.txt
|   |   |               119.png
|   |   |               119.txt
|   |   |               120.png
|   |   |               120.txt
|   |   |               121.png
|   |   |               121.txt
|   |   |               122.png
|   |   |               122.txt
|   |   |               123.png
|   |   |               123.txt
|   |   |               124.png
|   |   |               124.txt
|   |   |               125.png
|   |   |               125.txt
|   |   |               126.png
|   |   |               126.txt
|   |   |               127.png
|   |   |               127.txt
|   |   |               128.png
|   |   |               128.txt
|   |   |               129.png
|   |   |               129.txt
|   |   |               130.png
|   |   |               130.txt
|   |   |               131.png
|   |   |               131.txt
|   |   |               132.png
|   |   |               132.txt
|   |   |               133.png
|   |   |               133.txt
|   |   |               134.png
|   |   |               134.txt
|   |   |               135.png
|   |   |               135.txt
|   |   |               136.png
|   |   |               136.txt
|   |   |               137.png
|   |   |               137.txt
|   |   |               138.png
|   |   |               138.txt
|   |   |               139.png
|   |   |               139.txt
|   |   |               140.png
|   |   |               140.txt
|   |   |               141.png
|   |   |               141.txt
|   |   |               142.png
|   |   |               142.txt
|   |   |               143.png
|   |   |               143.txt
|   |   |               144.png
|   |   |               144.txt
|   |   |               145.png
|   |   |               145.txt
|   |   |               146.png
|   |   |               146.txt
|   |   |               147.png
|   |   |               147.txt
|   |   |               148.png
|   |   |               148.txt
|   |   |               149.png
|   |   |               149.txt
|   |   |               150.png
|   |   |               150.txt
|   |   |               151.png
|   |   |               151.txt
|   |   |               152.png
|   |   |               152.txt
|   |   |               153.png
|   |   |               153.txt
|   |   |               154.png
|   |   |               154.txt
|   |   |               155.png
|   |   |               155.txt
|   |   |               156.png
|   |   |               156.txt
|   |   |               157.png
|   |   |               157.txt
|   |   |               158.png
|   |   |               158.txt
|   |   |               159.png
|   |   |               159.txt
|   |   |               160.png
|   |   |               160.txt
|   |   |               161.png
|   |   |               161.txt
|   |   |               162.png
|   |   |               162.txt
|   |   |               163.png
|   |   |               163.txt
|   |   |               164.png
|   |   |               164.txt
|   |   |               165.png
|   |   |               165.txt
|   |   |               166.png
|   |   |               166.txt
|   |   |               167.png
|   |   |               167.txt
|   |   |               168.png
|   |   |               168.txt
|   |   |               169.png
|   |   |               169.txt
|   |   |               170.png
|   |   |               170.txt
|   |   |               171.png
|   |   |               171.txt
|   |   |               172.png
|   |   |               172.txt
|   |   |               173.png
|   |   |               173.txt
|   |   |               174.png
|   |   |               174.txt
|   |   |               175.png
|   |   |               175.txt
|   |   |               176.png
|   |   |               176.txt
|   |   |               177.png
|   |   |               177.txt
|   |   |               178.png
|   |   |               178.txt
|   |   |               179.png
|   |   |               179.txt
|   |   |               180.png
|   |   |               180.txt
|   |   |               181.png
|   |   |               181.txt
|   |   |               182.png
|   |   |               182.txt
|   |   |               183.png
|   |   |               183.txt
|   |   |               184.png
|   |   |               184.txt
|   |   |               185.png
|   |   |               185.txt
|   |   |               186.png
|   |   |               186.txt
|   |   |               187.png
|   |   |               187.txt
|   |   |               188.png
|   |   |               188.txt
|   |   |               189.png
|   |   |               189.txt
|   |   |               190.png
|   |   |               190.txt
|   |   |               191.png
|   |   |               191.txt
|   |   |               192.png
|   |   |               192.txt
|   |   |               193.png
|   |   |               193.txt
|   |   |               194.png
|   |   |               194.txt
|   |   |               195.png
|   |   |               195.txt
|   |   |               196.png
|   |   |               196.txt
|   |   |               197.png
|   |   |               197.txt
|   |   |               198.png
|   |   |               198.txt
|   |   |               199.png
|   |   |               199.txt
|   |   |               200.png
|   |   |               200.txt
|   |   |               201.png
|   |   |               201.txt
|   |   |               202.png
|   |   |               202.txt
|   |   |               203.png
|   |   |               203.txt
|   |   |               204.png
|   |   |               204.txt
|   |   |               205.png
|   |   |               205.txt
|   |   |               206.png
|   |   |               206.txt
|   |   |               207.png
|   |   |               207.txt
|   |   |               208.png
|   |   |               208.txt
|   |   |               209.png
|   |   |               209.txt
|   |   |               210.png
|   |   |               210.txt
|   |   |               211.png
|   |   |               211.txt
|   |   |               212.png
|   |   |               212.txt
|   |   |               213.png
|   |   |               213.txt
|   |   |               214.png
|   |   |               214.txt
|   |   |               215.png
|   |   |               215.txt
|   |   |               216.png
|   |   |               216.txt
|   |   |               217.png
|   |   |               217.txt
|   |   |               218.png
|   |   |               218.txt
|   |   |               219.png
|   |   |               219.txt
|   |   |               220.png
|   |   |               220.txt
|   |   |               221.png
|   |   |               221.txt
|   |   |               222.png
|   |   |               222.txt
|   |   |               223.png
|   |   |               223.txt
|   |   |               224.png
|   |   |               224.txt
|   |   |               225.png
|   |   |               225.txt
|   |   |               226.png
|   |   |               226.txt
|   |   |               227.png
|   |   |               227.txt
|   |   |               228.png
|   |   |               228.txt
|   |   |               229.png
|   |   |               229.txt
|   |   |               230.png
|   |   |               230.txt
|   |   |               231.png
|   |   |               231.txt
|   |   |               232.png
|   |   |               232.txt
|   |   |               233.png
|   |   |               233.txt
|   |   |               234.png
|   |   |               234.txt
|   |   |               235.png
|   |   |               235.txt
|   |   |               236.png
|   |   |               236.txt
|   |   |               237.png
|   |   |               237.txt
|   |   |               238.png
|   |   |               238.txt
|   |   |               239.png
|   |   |               239.txt
|   |   |               240.png
|   |   |               240.txt
|   |   |               241.png
|   |   |               241.txt
|   |   |               242.png
|   |   |               242.txt
|   |   |               243.png
|   |   |               243.txt
|   |   |               244.png
|   |   |               244.txt
|   |   |               245.png
|   |   |               245.txt
|   |   |               246.png
|   |   |               246.txt
|   |   |               247.png
|   |   |               247.txt
|   |   |               248.png
|   |   |               248.txt
|   |   |               249.png
|   |   |               249.txt
|   |   |               250.png
|   |   |               250.txt
|   |   |               251.png
|   |   |               251.txt
|   |   |               252.png
|   |   |               252.txt
|   |   |               253.png
|   |   |               253.txt
|   |   |               254.png
|   |   |               254.txt
|   |   |               255.png
|   |   |               255.txt
|   |   |               256.png
|   |   |               256.txt
|   |   |               257.png
|   |   |               257.txt
|   |   |               258.png
|   |   |               258.txt
|   |   |               259.png
|   |   |               259.txt
|   |   |               260.png
|   |   |               260.txt
|   |   |               261.png
|   |   |               261.txt
|   |   |               262.png
|   |   |               262.txt
|   |   |               263.png
|   |   |               263.txt
|   |   |               264.png
|   |   |               264.txt
|   |   |               265.png
|   |   |               265.txt
|   |   |               266.png
|   |   |               266.txt
|   |   |               267.png
|   |   |               267.txt
|   |   |               268.png
|   |   |               268.txt
|   |   |               269.png
|   |   |               269.txt
|   |   |               270.png
|   |   |               270.txt
|   |   |               271.png
|   |   |               271.txt
|   |   |               272.png
|   |   |               272.txt
|   |   |               273.png
|   |   |               273.txt
|   |   |               274.png
|   |   |               274.txt
|   |   |               275.png
|   |   |               275.txt
|   |   |               276.png
|   |   |               276.txt
|   |   |               277.png
|   |   |               277.txt
|   |   |               278.png
|   |   |               278.txt
|   |   |               279.png
|   |   |               279.txt
|   |   |               280.png
|   |   |               280.txt
|   |   |               281.png
|   |   |               281.txt
|   |   |               282.png
|   |   |               282.txt
|   |   |               283.png
|   |   |               283.txt
|   |   |               284.png
|   |   |               284.txt
|   |   |               285.png
|   |   |               285.txt
|   |   |               286.png
|   |   |               286.txt
|   |   |               287.png
|   |   |               287.txt
|   |   |               288.png
|   |   |               288.txt
|   |   |               289.png
|   |   |               289.txt
|   |   |               290.png
|   |   |               290.txt
|   |   |               291.png
|   |   |               291.txt
|   |   |               292.png
|   |   |               292.txt
|   |   |               293.png
|   |   |               293.txt
|   |   |               294.png
|   |   |               294.txt
|   |   |               295.png
|   |   |               295.txt
|   |   |               296.png
|   |   |               296.txt
|   |   |               297.png
|   |   |               297.txt
|   |   |               298.png
|   |   |               298.txt
|   |   |               299.png
|   |   |               299.txt
|   |   |               300.png
|   |   |               300.txt
|   |   |               301.png
|   |   |               301.txt
|   |   |               302.png
|   |   |               302.txt
|   |   |               303.png
|   |   |               303.txt
|   |   |               304.png
|   |   |               304.txt
|   |   |               305.png
|   |   |               305.txt
|   |   |               306.png
|   |   |               306.txt
|   |   |               307.png
|   |   |               307.txt
|   |   |               308.png
|   |   |               308.txt
|   |   |               309.png
|   |   |               309.txt
|   |   |               310.png
|   |   |               310.txt
|   |   |               311.png
|   |   |               311.txt
|   |   |               312.png
|   |   |               312.txt
|   |   |               313.png
|   |   |               313.txt
|   |   |               314.png
|   |   |               314.txt
|   |   |               315.png
|   |   |               315.txt
|   |   |               316.png
|   |   |               316.txt
|   |   |               317.png
|   |   |               317.txt
|   |   |               318.png
|   |   |               318.txt
|   |   |               319.png
|   |   |               319.txt
|   |   |               summary.json
|   |   |               
|   |   +---tile
|   |   |   |   license.txt
|   |   |   |   normal_captions_index.json
|   |   |   |   readme.txt
|   |   |   |   
|   |   |   +---ground_truth
|   |   |   |   +---crack
|   |   |   |   |       000_mask.png
|   |   |   |   |       001_mask.png
|   |   |   |   |       002_mask.png
|   |   |   |   |       003_mask.png
|   |   |   |   |       004_mask.png
|   |   |   |   |       005_mask.png
|   |   |   |   |       006_mask.png
|   |   |   |   |       007_mask.png
|   |   |   |   |       008_mask.png
|   |   |   |   |       009_mask.png
|   |   |   |   |       010_mask.png
|   |   |   |   |       011_mask.png
|   |   |   |   |       012_mask.png
|   |   |   |   |       013_mask.png
|   |   |   |   |       014_mask.png
|   |   |   |   |       015_mask.png
|   |   |   |   |       016_mask.png
|   |   |   |   |       
|   |   |   |   +---glue_strip
|   |   |   |   |       000_mask.png
|   |   |   |   |       001_mask.png
|   |   |   |   |       002_mask.png
|   |   |   |   |       003_mask.png
|   |   |   |   |       004_mask.png
|   |   |   |   |       005_mask.png
|   |   |   |   |       006_mask.png
|   |   |   |   |       007_mask.png
|   |   |   |   |       008_mask.png
|   |   |   |   |       009_mask.png
|   |   |   |   |       010_mask.png
|   |   |   |   |       011_mask.png
|   |   |   |   |       012_mask.png
|   |   |   |   |       013_mask.png
|   |   |   |   |       014_mask.png
|   |   |   |   |       015_mask.png
|   |   |   |   |       016_mask.png
|   |   |   |   |       017_mask.png
|   |   |   |   |       
|   |   |   |   +---gray_stroke
|   |   |   |   |       000_mask.png
|   |   |   |   |       001_mask.png
|   |   |   |   |       002_mask.png
|   |   |   |   |       003_mask.png
|   |   |   |   |       004_mask.png
|   |   |   |   |       005_mask.png
|   |   |   |   |       006_mask.png
|   |   |   |   |       007_mask.png
|   |   |   |   |       008_mask.png
|   |   |   |   |       009_mask.png
|   |   |   |   |       010_mask.png
|   |   |   |   |       011_mask.png
|   |   |   |   |       012_mask.png
|   |   |   |   |       013_mask.png
|   |   |   |   |       014_mask.png
|   |   |   |   |       015_mask.png
|   |   |   |   |       
|   |   |   |   +---oil
|   |   |   |   |       000_mask.png
|   |   |   |   |       001_mask.png
|   |   |   |   |       002_mask.png
|   |   |   |   |       003_mask.png
|   |   |   |   |       004_mask.png
|   |   |   |   |       005_mask.png
|   |   |   |   |       006_mask.png
|   |   |   |   |       007_mask.png
|   |   |   |   |       008_mask.png
|   |   |   |   |       009_mask.png
|   |   |   |   |       010_mask.png
|   |   |   |   |       011_mask.png
|   |   |   |   |       012_mask.png
|   |   |   |   |       013_mask.png
|   |   |   |   |       014_mask.png
|   |   |   |   |       015_mask.png
|   |   |   |   |       016_mask.png
|   |   |   |   |       017_mask.png
|   |   |   |   |       
|   |   |   |   \---rough
|   |   |   |           000_mask.png
|   |   |   |           001_mask.png
|   |   |   |           002_mask.png
|   |   |   |           003_mask.png
|   |   |   |           004_mask.png
|   |   |   |           005_mask.png
|   |   |   |           006_mask.png
|   |   |   |           007_mask.png
|   |   |   |           008_mask.png
|   |   |   |           009_mask.png
|   |   |   |           010_mask.png
|   |   |   |           011_mask.png
|   |   |   |           012_mask.png
|   |   |   |           013_mask.png
|   |   |   |           014_mask.png
|   |   |   |           
|   |   |   +---test
|   |   |   |   +---crack
|   |   |   |   |       000.png
|   |   |   |   |       000.txt
|   |   |   |   |       001.png
|   |   |   |   |       001.txt
|   |   |   |   |       002.png
|   |   |   |   |       002.txt
|   |   |   |   |       003.png
|   |   |   |   |       003.txt
|   |   |   |   |       004.png
|   |   |   |   |       004.txt
|   |   |   |   |       005.png
|   |   |   |   |       005.txt
|   |   |   |   |       006.png
|   |   |   |   |       006.txt
|   |   |   |   |       007.png
|   |   |   |   |       007.txt
|   |   |   |   |       008.png
|   |   |   |   |       008.txt
|   |   |   |   |       009.png
|   |   |   |   |       009.txt
|   |   |   |   |       010.png
|   |   |   |   |       010.txt
|   |   |   |   |       011.png
|   |   |   |   |       011.txt
|   |   |   |   |       012.png
|   |   |   |   |       012.txt
|   |   |   |   |       013.png
|   |   |   |   |       013.txt
|   |   |   |   |       014.png
|   |   |   |   |       014.txt
|   |   |   |   |       015.png
|   |   |   |   |       015.txt
|   |   |   |   |       016.png
|   |   |   |   |       016.txt
|   |   |   |   |       summary.json
|   |   |   |   |       
|   |   |   |   +---glue_strip
|   |   |   |   |       000.png
|   |   |   |   |       000.txt
|   |   |   |   |       001.png
|   |   |   |   |       001.txt
|   |   |   |   |       002.png
|   |   |   |   |       002.txt
|   |   |   |   |       003.png
|   |   |   |   |       003.txt
|   |   |   |   |       004.png
|   |   |   |   |       004.txt
|   |   |   |   |       005.png
|   |   |   |   |       005.txt
|   |   |   |   |       006.png
|   |   |   |   |       006.txt
|   |   |   |   |       007.png
|   |   |   |   |       007.txt
|   |   |   |   |       008.png
|   |   |   |   |       008.txt
|   |   |   |   |       009.png
|   |   |   |   |       009.txt
|   |   |   |   |       010.png
|   |   |   |   |       010.txt
|   |   |   |   |       011.png
|   |   |   |   |       011.txt
|   |   |   |   |       012.png
|   |   |   |   |       012.txt
|   |   |   |   |       013.png
|   |   |   |   |       013.txt
|   |   |   |   |       014.png
|   |   |   |   |       014.txt
|   |   |   |   |       015.png
|   |   |   |   |       015.txt
|   |   |   |   |       016.png
|   |   |   |   |       016.txt
|   |   |   |   |       017.png
|   |   |   |   |       017.txt
|   |   |   |   |       summary.json
|   |   |   |   |       
|   |   |   |   +---good
|   |   |   |   |       000.png
|   |   |   |   |       000.txt
|   |   |   |   |       001.png
|   |   |   |   |       001.txt
|   |   |   |   |       002.png
|   |   |   |   |       002.txt
|   |   |   |   |       003.png
|   |   |   |   |       003.txt
|   |   |   |   |       004.png
|   |   |   |   |       004.txt
|   |   |   |   |       005.png
|   |   |   |   |       005.txt
|   |   |   |   |       006.png
|   |   |   |   |       006.txt
|   |   |   |   |       007.png
|   |   |   |   |       007.txt
|   |   |   |   |       008.png
|   |   |   |   |       008.txt
|   |   |   |   |       009.png
|   |   |   |   |       009.txt
|   |   |   |   |       010.png
|   |   |   |   |       010.txt
|   |   |   |   |       011.png
|   |   |   |   |       011.txt
|   |   |   |   |       012.png
|   |   |   |   |       012.txt
|   |   |   |   |       013.png
|   |   |   |   |       013.txt
|   |   |   |   |       014.png
|   |   |   |   |       014.txt
|   |   |   |   |       015.png
|   |   |   |   |       015.txt
|   |   |   |   |       016.png
|   |   |   |   |       016.txt
|   |   |   |   |       017.png
|   |   |   |   |       017.txt
|   |   |   |   |       018.png
|   |   |   |   |       018.txt
|   |   |   |   |       019.png
|   |   |   |   |       019.txt
|   |   |   |   |       020.png
|   |   |   |   |       020.txt
|   |   |   |   |       021.png
|   |   |   |   |       021.txt
|   |   |   |   |       022.png
|   |   |   |   |       022.txt
|   |   |   |   |       023.png
|   |   |   |   |       023.txt
|   |   |   |   |       024.png
|   |   |   |   |       024.txt
|   |   |   |   |       025.png
|   |   |   |   |       025.txt
|   |   |   |   |       026.png
|   |   |   |   |       026.txt
|   |   |   |   |       027.png
|   |   |   |   |       027.txt
|   |   |   |   |       028.png
|   |   |   |   |       028.txt
|   |   |   |   |       029.png
|   |   |   |   |       029.txt
|   |   |   |   |       030.png
|   |   |   |   |       030.txt
|   |   |   |   |       031.png
|   |   |   |   |       031.txt
|   |   |   |   |       032.png
|   |   |   |   |       032.txt
|   |   |   |   |       summary.json
|   |   |   |   |       
|   |   |   |   +---gray_stroke
|   |   |   |   |       000.png
|   |   |   |   |       000.txt
|   |   |   |   |       001.png
|   |   |   |   |       001.txt
|   |   |   |   |       002.png
|   |   |   |   |       002.txt
|   |   |   |   |       003.png
|   |   |   |   |       003.txt
|   |   |   |   |       004.png
|   |   |   |   |       004.txt
|   |   |   |   |       005.png
|   |   |   |   |       005.txt
|   |   |   |   |       006.png
|   |   |   |   |       006.txt
|   |   |   |   |       007.png
|   |   |   |   |       007.txt
|   |   |   |   |       008.png
|   |   |   |   |       008.txt
|   |   |   |   |       009.png
|   |   |   |   |       009.txt
|   |   |   |   |       010.png
|   |   |   |   |       010.txt
|   |   |   |   |       011.png
|   |   |   |   |       011.txt
|   |   |   |   |       012.png
|   |   |   |   |       012.txt
|   |   |   |   |       013.png
|   |   |   |   |       013.txt
|   |   |   |   |       014.png
|   |   |   |   |       014.txt
|   |   |   |   |       015.png
|   |   |   |   |       015.txt
|   |   |   |   |       summary.json
|   |   |   |   |       
|   |   |   |   +---oil
|   |   |   |   |       000.png
|   |   |   |   |       000.txt
|   |   |   |   |       001.png
|   |   |   |   |       001.txt
|   |   |   |   |       002.png
|   |   |   |   |       002.txt
|   |   |   |   |       003.png
|   |   |   |   |       003.txt
|   |   |   |   |       004.png
|   |   |   |   |       004.txt
|   |   |   |   |       005.png
|   |   |   |   |       005.txt
|   |   |   |   |       006.png
|   |   |   |   |       006.txt
|   |   |   |   |       007.png
|   |   |   |   |       007.txt
|   |   |   |   |       008.png
|   |   |   |   |       008.txt
|   |   |   |   |       009.png
|   |   |   |   |       009.txt
|   |   |   |   |       010.png
|   |   |   |   |       010.txt
|   |   |   |   |       011.png
|   |   |   |   |       011.txt
|   |   |   |   |       012.png
|   |   |   |   |       012.txt
|   |   |   |   |       013.png
|   |   |   |   |       013.txt
|   |   |   |   |       014.png
|   |   |   |   |       014.txt
|   |   |   |   |       015.png
|   |   |   |   |       015.txt
|   |   |   |   |       016.png
|   |   |   |   |       016.txt
|   |   |   |   |       017.png
|   |   |   |   |       017.txt
|   |   |   |   |       summary.json
|   |   |   |   |       
|   |   |   |   \---rough
|   |   |   |           000.png
|   |   |   |           000.txt
|   |   |   |           001.png
|   |   |   |           001.txt
|   |   |   |           002.png
|   |   |   |           002.txt
|   |   |   |           003.png
|   |   |   |           003.txt
|   |   |   |           004.png
|   |   |   |           004.txt
|   |   |   |           005.png
|   |   |   |           005.txt
|   |   |   |           006.png
|   |   |   |           006.txt
|   |   |   |           007.png
|   |   |   |           007.txt
|   |   |   |           008.png
|   |   |   |           008.txt
|   |   |   |           009.png
|   |   |   |           009.txt
|   |   |   |           010.png
|   |   |   |           010.txt
|   |   |   |           011.png
|   |   |   |           011.txt
|   |   |   |           012.png
|   |   |   |           012.txt
|   |   |   |           013.png
|   |   |   |           013.txt
|   |   |   |           014.png
|   |   |   |           014.txt
|   |   |   |           summary.json
|   |   |   |           
|   |   |   \---train
|   |   |       \---good
|   |   |               000.png
|   |   |               000.txt
|   |   |               001.png
|   |   |               001.txt
|   |   |               002.png
|   |   |               002.txt
|   |   |               003.png
|   |   |               003.txt
|   |   |               004.png
|   |   |               004.txt
|   |   |               005.png
|   |   |               005.txt
|   |   |               006.png
|   |   |               006.txt
|   |   |               007.png
|   |   |               007.txt
|   |   |               008.png
|   |   |               008.txt
|   |   |               009.png
|   |   |               009.txt
|   |   |               010.png
|   |   |               010.txt
|   |   |               011.png
|   |   |               011.txt
|   |   |               012.png
|   |   |               012.txt
|   |   |               013.png
|   |   |               013.txt
|   |   |               014.png
|   |   |               014.txt
|   |   |               015.png
|   |   |               015.txt
|   |   |               016.png
|   |   |               016.txt
|   |   |               017.png
|   |   |               017.txt
|   |   |               018.png
|   |   |               018.txt
|   |   |               019.png
|   |   |               019.txt
|   |   |               020.png
|   |   |               020.txt
|   |   |               021.png
|   |   |               021.txt
|   |   |               022.png
|   |   |               022.txt
|   |   |               023.png
|   |   |               023.txt
|   |   |               024.png
|   |   |               024.txt
|   |   |               025.png
|   |   |               025.txt
|   |   |               026.png
|   |   |               026.txt
|   |   |               027.png
|   |   |               027.txt
|   |   |               028.png
|   |   |               028.txt
|   |   |               029.png
|   |   |               029.txt
|   |   |               030.png
|   |   |               030.txt
|   |   |               031.png
|   |   |               031.txt
|   |   |               032.png
|   |   |               032.txt
|   |   |               033.png
|   |   |               033.txt
|   |   |               034.png
|   |   |               034.txt
|   |   |               035.png
|   |   |               035.txt
|   |   |               036.png
|   |   |               036.txt
|   |   |               037.png
|   |   |               037.txt
|   |   |               038.png
|   |   |               038.txt
|   |   |               039.png
|   |   |               039.txt
|   |   |               040.png
|   |   |               040.txt
|   |   |               041.png
|   |   |               041.txt
|   |   |               042.png
|   |   |               042.txt
|   |   |               043.png
|   |   |               043.txt
|   |   |               044.png
|   |   |               044.txt
|   |   |               045.png
|   |   |               045.txt
|   |   |               046.png
|   |   |               046.txt
|   |   |               047.png
|   |   |               047.txt
|   |   |               048.png
|   |   |               048.txt
|   |   |               049.png
|   |   |               049.txt
|   |   |               050.png
|   |   |               050.txt
|   |   |               051.png
|   |   |               051.txt
|   |   |               052.png
|   |   |               052.txt
|   |   |               053.png
|   |   |               053.txt
|   |   |               054.png
|   |   |               054.txt
|   |   |               055.png
|   |   |               055.txt
|   |   |               056.png
|   |   |               056.txt
|   |   |               057.png
|   |   |               057.txt
|   |   |               058.png
|   |   |               058.txt
|   |   |               059.png
|   |   |               059.txt
|   |   |               060.png
|   |   |               060.txt
|   |   |               061.png
|   |   |               061.txt
|   |   |               062.png
|   |   |               062.txt
|   |   |               063.png
|   |   |               063.txt
|   |   |               064.png
|   |   |               064.txt
|   |   |               065.png
|   |   |               065.txt
|   |   |               066.png
|   |   |               066.txt
|   |   |               067.png
|   |   |               067.txt
|   |   |               068.png
|   |   |               068.txt
|   |   |               069.png
|   |   |               069.txt
|   |   |               070.png
|   |   |               070.txt
|   |   |               071.png
|   |   |               071.txt
|   |   |               072.png
|   |   |               072.txt
|   |   |               073.png
|   |   |               073.txt
|   |   |               074.png
|   |   |               074.txt
|   |   |               075.png
|   |   |               075.txt
|   |   |               076.png
|   |   |               076.txt
|   |   |               077.png
|   |   |               077.txt
|   |   |               078.png
|   |   |               078.txt
|   |   |               079.png
|   |   |               079.txt
|   |   |               080.png
|   |   |               080.txt
|   |   |               081.png
|   |   |               081.txt
|   |   |               082.png
|   |   |               082.txt
|   |   |               083.png
|   |   |               083.txt
|   |   |               084.png
|   |   |               084.txt
|   |   |               085.png
|   |   |               085.txt
|   |   |               086.png
|   |   |               086.txt
|   |   |               087.png
|   |   |               087.txt
|   |   |               088.png
|   |   |               088.txt
|   |   |               089.png
|   |   |               089.txt
|   |   |               090.png
|   |   |               090.txt
|   |   |               091.png
|   |   |               091.txt
|   |   |               092.png
|   |   |               092.txt
|   |   |               093.png
|   |   |               093.txt
|   |   |               094.png
|   |   |               094.txt
|   |   |               095.png
|   |   |               095.txt
|   |   |               096.png
|   |   |               096.txt
|   |   |               097.png
|   |   |               097.txt
|   |   |               098.png
|   |   |               098.txt
|   |   |               099.png
|   |   |               099.txt
|   |   |               100.png
|   |   |               100.txt
|   |   |               101.png
|   |   |               101.txt
|   |   |               102.png
|   |   |               102.txt
|   |   |               103.png
|   |   |               103.txt
|   |   |               104.png
|   |   |               104.txt
|   |   |               105.png
|   |   |               105.txt
|   |   |               106.png
|   |   |               106.txt
|   |   |               107.png
|   |   |               107.txt
|   |   |               108.png
|   |   |               108.txt
|   |   |               109.png
|   |   |               109.txt
|   |   |               110.png
|   |   |               110.txt
|   |   |               111.png
|   |   |               111.txt
|   |   |               112.png
|   |   |               112.txt
|   |   |               113.png
|   |   |               113.txt
|   |   |               114.png
|   |   |               114.txt
|   |   |               115.png
|   |   |               115.txt
|   |   |               116.png
|   |   |               116.txt
|   |   |               117.png
|   |   |               117.txt
|   |   |               118.png
|   |   |               118.txt
|   |   |               119.png
|   |   |               119.txt
|   |   |               120.png
|   |   |               120.txt
|   |   |               121.png
|   |   |               121.txt
|   |   |               122.png
|   |   |               122.txt
|   |   |               123.png
|   |   |               123.txt
|   |   |               124.png
|   |   |               124.txt
|   |   |               125.png
|   |   |               125.txt
|   |   |               126.png
|   |   |               126.txt
|   |   |               127.png
|   |   |               127.txt
|   |   |               128.png
|   |   |               128.txt
|   |   |               129.png
|   |   |               129.txt
|   |   |               130.png
|   |   |               130.txt
|   |   |               131.png
|   |   |               131.txt
|   |   |               132.png
|   |   |               132.txt
|   |   |               133.png
|   |   |               133.txt
|   |   |               134.png
|   |   |               134.txt
|   |   |               135.png
|   |   |               135.txt
|   |   |               136.png
|   |   |               136.txt
|   |   |               137.png
|   |   |               137.txt
|   |   |               138.png
|   |   |               138.txt
|   |   |               139.png
|   |   |               139.txt
|   |   |               140.png
|   |   |               140.txt
|   |   |               141.png
|   |   |               141.txt
|   |   |               142.png
|   |   |               142.txt
|   |   |               143.png
|   |   |               143.txt
|   |   |               144.png
|   |   |               144.txt
|   |   |               145.png
|   |   |               145.txt
|   |   |               146.png
|   |   |               146.txt
|   |   |               147.png
|   |   |               147.txt
|   |   |               148.png
|   |   |               148.txt
|   |   |               149.png
|   |   |               149.txt
|   |   |               150.png
|   |   |               150.txt
|   |   |               151.png
|   |   |               151.txt
|   |   |               152.png
|   |   |               152.txt
|   |   |               153.png
|   |   |               153.txt
|   |   |               154.png
|   |   |               154.txt
|   |   |               155.png
|   |   |               155.txt
|   |   |               156.png
|   |   |               156.txt
|   |   |               157.png
|   |   |               157.txt
|   |   |               158.png
|   |   |               158.txt
|   |   |               159.png
|   |   |               159.txt
|   |   |               160.png
|   |   |               160.txt
|   |   |               161.png
|   |   |               161.txt
|   |   |               162.png
|   |   |               162.txt
|   |   |               163.png
|   |   |               163.txt
|   |   |               164.png
|   |   |               164.txt
|   |   |               165.png
|   |   |               165.txt
|   |   |               166.png
|   |   |               166.txt
|   |   |               167.png
|   |   |               167.txt
|   |   |               168.png
|   |   |               168.txt
|   |   |               169.png
|   |   |               169.txt
|   |   |               170.png
|   |   |               170.txt
|   |   |               171.png
|   |   |               171.txt
|   |   |               172.png
|   |   |               172.txt
|   |   |               173.png
|   |   |               173.txt
|   |   |               174.png
|   |   |               174.txt
|   |   |               175.png
|   |   |               175.txt
|   |   |               176.png
|   |   |               176.txt
|   |   |               177.png
|   |   |               177.txt
|   |   |               178.png
|   |   |               178.txt
|   |   |               179.png
|   |   |               179.txt
|   |   |               180.png
|   |   |               180.txt
|   |   |               181.png
|   |   |               181.txt
|   |   |               182.png
|   |   |               182.txt
|   |   |               183.png
|   |   |               183.txt
|   |   |               184.png
|   |   |               184.txt
|   |   |               185.png
|   |   |               185.txt
|   |   |               186.png
|   |   |               186.txt
|   |   |               187.png
|   |   |               187.txt
|   |   |               188.png
|   |   |               188.txt
|   |   |               189.png
|   |   |               189.txt
|   |   |               190.png
|   |   |               190.txt
|   |   |               191.png
|   |   |               191.txt
|   |   |               192.png
|   |   |               192.txt
|   |   |               193.png
|   |   |               193.txt
|   |   |               194.png
|   |   |               194.txt
|   |   |               195.png
|   |   |               195.txt
|   |   |               196.png
|   |   |               196.txt
|   |   |               197.png
|   |   |               197.txt
|   |   |               198.png
|   |   |               198.txt
|   |   |               199.png
|   |   |               199.txt
|   |   |               200.png
|   |   |               200.txt
|   |   |               201.png
|   |   |               201.txt
|   |   |               202.png
|   |   |               202.txt
|   |   |               203.png
|   |   |               203.txt
|   |   |               204.png
|   |   |               204.txt
|   |   |               205.png
|   |   |               205.txt
|   |   |               206.png
|   |   |               206.txt
|   |   |               207.png
|   |   |               207.txt
|   |   |               208.png
|   |   |               208.txt
|   |   |               209.png
|   |   |               209.txt
|   |   |               210.png
|   |   |               210.txt
|   |   |               211.png
|   |   |               211.txt
|   |   |               212.png
|   |   |               212.txt
|   |   |               213.png
|   |   |               213.txt
|   |   |               214.png
|   |   |               214.txt
|   |   |               215.png
|   |   |               215.txt
|   |   |               216.png
|   |   |               216.txt
|   |   |               217.png
|   |   |               217.txt
|   |   |               218.png
|   |   |               218.txt
|   |   |               219.png
|   |   |               219.txt
|   |   |               220.png
|   |   |               220.txt
|   |   |               221.png
|   |   |               221.txt
|   |   |               222.png
|   |   |               222.txt
|   |   |               223.png
|   |   |               223.txt
|   |   |               224.png
|   |   |               224.txt
|   |   |               225.png
|   |   |               225.txt
|   |   |               226.png
|   |   |               226.txt
|   |   |               227.png
|   |   |               227.txt
|   |   |               228.png
|   |   |               228.txt
|   |   |               229.png
|   |   |               229.txt
|   |   |               summary.json
|   |   |               
|   |   +---toothbrush
|   |   |   |   license.txt
|   |   |   |   normal_captions_index.json
|   |   |   |   readme.txt
|   |   |   |   
|   |   |   +---ground_truth
|   |   |   |   \---defective
|   |   |   |           000_mask.png
|   |   |   |           001_mask.png
|   |   |   |           002_mask.png
|   |   |   |           003_mask.png
|   |   |   |           004_mask.png
|   |   |   |           005_mask.png
|   |   |   |           006_mask.png
|   |   |   |           007_mask.png
|   |   |   |           008_mask.png
|   |   |   |           009_mask.png
|   |   |   |           010_mask.png
|   |   |   |           011_mask.png
|   |   |   |           012_mask.png
|   |   |   |           013_mask.png
|   |   |   |           014_mask.png
|   |   |   |           015_mask.png
|   |   |   |           016_mask.png
|   |   |   |           017_mask.png
|   |   |   |           018_mask.png
|   |   |   |           019_mask.png
|   |   |   |           020_mask.png
|   |   |   |           021_mask.png
|   |   |   |           022_mask.png
|   |   |   |           023_mask.png
|   |   |   |           024_mask.png
|   |   |   |           025_mask.png
|   |   |   |           026_mask.png
|   |   |   |           027_mask.png
|   |   |   |           028_mask.png
|   |   |   |           029_mask.png
|   |   |   |           
|   |   |   +---test
|   |   |   |   +---defective
|   |   |   |   |       000.png
|   |   |   |   |       000.txt
|   |   |   |   |       001.png
|   |   |   |   |       001.txt
|   |   |   |   |       002.png
|   |   |   |   |       002.txt
|   |   |   |   |       003.png
|   |   |   |   |       003.txt
|   |   |   |   |       004.png
|   |   |   |   |       004.txt
|   |   |   |   |       005.png
|   |   |   |   |       005.txt
|   |   |   |   |       006.png
|   |   |   |   |       006.txt
|   |   |   |   |       007.png
|   |   |   |   |       007.txt
|   |   |   |   |       008.png
|   |   |   |   |       008.txt
|   |   |   |   |       009.png
|   |   |   |   |       009.txt
|   |   |   |   |       010.png
|   |   |   |   |       010.txt
|   |   |   |   |       011.png
|   |   |   |   |       011.txt
|   |   |   |   |       012.png
|   |   |   |   |       012.txt
|   |   |   |   |       013.png
|   |   |   |   |       013.txt
|   |   |   |   |       014.png
|   |   |   |   |       014.txt
|   |   |   |   |       015.png
|   |   |   |   |       015.txt
|   |   |   |   |       016.png
|   |   |   |   |       016.txt
|   |   |   |   |       017.png
|   |   |   |   |       017.txt
|   |   |   |   |       018.png
|   |   |   |   |       018.txt
|   |   |   |   |       019.png
|   |   |   |   |       019.txt
|   |   |   |   |       020.png
|   |   |   |   |       020.txt
|   |   |   |   |       021.png
|   |   |   |   |       021.txt
|   |   |   |   |       022.png
|   |   |   |   |       022.txt
|   |   |   |   |       023.png
|   |   |   |   |       023.txt
|   |   |   |   |       024.png
|   |   |   |   |       024.txt
|   |   |   |   |       025.png
|   |   |   |   |       025.txt
|   |   |   |   |       026.png
|   |   |   |   |       026.txt
|   |   |   |   |       027.png
|   |   |   |   |       027.txt
|   |   |   |   |       028.png
|   |   |   |   |       028.txt
|   |   |   |   |       029.png
|   |   |   |   |       029.txt
|   |   |   |   |       summary.json
|   |   |   |   |       
|   |   |   |   \---good
|   |   |   |           000.png
|   |   |   |           000.txt
|   |   |   |           001.png
|   |   |   |           001.txt
|   |   |   |           002.png
|   |   |   |           002.txt
|   |   |   |           003.png
|   |   |   |           003.txt
|   |   |   |           004.png
|   |   |   |           004.txt
|   |   |   |           005.png
|   |   |   |           005.txt
|   |   |   |           006.png
|   |   |   |           006.txt
|   |   |   |           007.png
|   |   |   |           007.txt
|   |   |   |           008.png
|   |   |   |           008.txt
|   |   |   |           009.png
|   |   |   |           009.txt
|   |   |   |           010.png
|   |   |   |           010.txt
|   |   |   |           011.png
|   |   |   |           011.txt
|   |   |   |           summary.json
|   |   |   |           
|   |   |   \---train
|   |   |       \---good
|   |   |               000.png
|   |   |               000.txt
|   |   |               001.png
|   |   |               001.txt
|   |   |               002.png
|   |   |               002.txt
|   |   |               003.png
|   |   |               003.txt
|   |   |               004.png
|   |   |               004.txt
|   |   |               005.png
|   |   |               005.txt
|   |   |               006.png
|   |   |               006.txt
|   |   |               007.png
|   |   |               007.txt
|   |   |               008.png
|   |   |               008.txt
|   |   |               009.png
|   |   |               009.txt
|   |   |               010.png
|   |   |               010.txt
|   |   |               011.png
|   |   |               011.txt
|   |   |               012.png
|   |   |               012.txt
|   |   |               013.png
|   |   |               013.txt
|   |   |               014.png
|   |   |               014.txt
|   |   |               015.png
|   |   |               015.txt
|   |   |               016.png
|   |   |               016.txt
|   |   |               017.png
|   |   |               017.txt
|   |   |               018.png
|   |   |               018.txt
|   |   |               019.png
|   |   |               019.txt
|   |   |               020.png
|   |   |               020.txt
|   |   |               021.png
|   |   |               021.txt
|   |   |               022.png
|   |   |               022.txt
|   |   |               023.png
|   |   |               023.txt
|   |   |               024.png
|   |   |               024.txt
|   |   |               025.png
|   |   |               025.txt
|   |   |               026.png
|   |   |               026.txt
|   |   |               027.png
|   |   |               027.txt
|   |   |               028.png
|   |   |               028.txt
|   |   |               029.png
|   |   |               029.txt
|   |   |               030.png
|   |   |               030.txt
|   |   |               031.png
|   |   |               031.txt
|   |   |               032.png
|   |   |               032.txt
|   |   |               033.png
|   |   |               033.txt
|   |   |               034.png
|   |   |               034.txt
|   |   |               035.png
|   |   |               035.txt
|   |   |               036.png
|   |   |               036.txt
|   |   |               037.png
|   |   |               037.txt
|   |   |               038.png
|   |   |               038.txt
|   |   |               039.png
|   |   |               039.txt
|   |   |               040.png
|   |   |               040.txt
|   |   |               041.png
|   |   |               041.txt
|   |   |               042.png
|   |   |               042.txt
|   |   |               043.png
|   |   |               043.txt
|   |   |               044.png
|   |   |               044.txt
|   |   |               045.png
|   |   |               045.txt
|   |   |               046.png
|   |   |               046.txt
|   |   |               047.png
|   |   |               047.txt
|   |   |               048.png
|   |   |               048.txt
|   |   |               049.png
|   |   |               049.txt
|   |   |               050.png
|   |   |               050.txt
|   |   |               051.png
|   |   |               051.txt
|   |   |               052.png
|   |   |               052.txt
|   |   |               053.png
|   |   |               053.txt
|   |   |               054.png
|   |   |               054.txt
|   |   |               055.png
|   |   |               055.txt
|   |   |               056.png
|   |   |               056.txt
|   |   |               057.png
|   |   |               057.txt
|   |   |               058.png
|   |   |               058.txt
|   |   |               059.png
|   |   |               059.txt
|   |   |               summary.json
|   |   |               
|   |   +---transistor
|   |   |   |   license.txt
|   |   |   |   normal_captions_index.json
|   |   |   |   readme.txt
|   |   |   |   
|   |   |   +---ground_truth
|   |   |   |   +---bent_lead
|   |   |   |   |       000_mask.png
|   |   |   |   |       001_mask.png
|   |   |   |   |       002_mask.png
|   |   |   |   |       003_mask.png
|   |   |   |   |       004_mask.png
|   |   |   |   |       005_mask.png
|   |   |   |   |       006_mask.png
|   |   |   |   |       007_mask.png
|   |   |   |   |       008_mask.png
|   |   |   |   |       009_mask.png
|   |   |   |   |       
|   |   |   |   +---cut_lead
|   |   |   |   |       000_mask.png
|   |   |   |   |       001_mask.png
|   |   |   |   |       002_mask.png
|   |   |   |   |       003_mask.png
|   |   |   |   |       004_mask.png
|   |   |   |   |       005_mask.png
|   |   |   |   |       006_mask.png
|   |   |   |   |       007_mask.png
|   |   |   |   |       008_mask.png
|   |   |   |   |       009_mask.png
|   |   |   |   |       
|   |   |   |   +---damaged_case
|   |   |   |   |       000_mask.png
|   |   |   |   |       001_mask.png
|   |   |   |   |       002_mask.png
|   |   |   |   |       003_mask.png
|   |   |   |   |       004_mask.png
|   |   |   |   |       005_mask.png
|   |   |   |   |       006_mask.png
|   |   |   |   |       007_mask.png
|   |   |   |   |       008_mask.png
|   |   |   |   |       009_mask.png
|   |   |   |   |       
|   |   |   |   \---misplaced
|   |   |   |           000_mask.png
|   |   |   |           001_mask.png
|   |   |   |           002_mask.png
|   |   |   |           003_mask.png
|   |   |   |           004_mask.png
|   |   |   |           005_mask.png
|   |   |   |           006_mask.png
|   |   |   |           007_mask.png
|   |   |   |           008_mask.png
|   |   |   |           009_mask.png
|   |   |   |           
|   |   |   +---test
|   |   |   |   +---bent_lead
|   |   |   |   |       000.png
|   |   |   |   |       000.txt
|   |   |   |   |       001.png
|   |   |   |   |       001.txt
|   |   |   |   |       002.png
|   |   |   |   |       002.txt
|   |   |   |   |       003.png
|   |   |   |   |       003.txt
|   |   |   |   |       004.png
|   |   |   |   |       004.txt
|   |   |   |   |       005.png
|   |   |   |   |       005.txt
|   |   |   |   |       006.png
|   |   |   |   |       006.txt
|   |   |   |   |       007.png
|   |   |   |   |       007.txt
|   |   |   |   |       008.png
|   |   |   |   |       008.txt
|   |   |   |   |       009.png
|   |   |   |   |       009.txt
|   |   |   |   |       summary.json
|   |   |   |   |       
|   |   |   |   +---cut_lead
|   |   |   |   |       000.png
|   |   |   |   |       000.txt
|   |   |   |   |       001.png
|   |   |   |   |       001.txt
|   |   |   |   |       002.png
|   |   |   |   |       002.txt
|   |   |   |   |       003.png
|   |   |   |   |       003.txt
|   |   |   |   |       004.png
|   |   |   |   |       004.txt
|   |   |   |   |       005.png
|   |   |   |   |       005.txt
|   |   |   |   |       006.png
|   |   |   |   |       006.txt
|   |   |   |   |       007.png
|   |   |   |   |       007.txt
|   |   |   |   |       008.png
|   |   |   |   |       008.txt
|   |   |   |   |       009.png
|   |   |   |   |       009.txt
|   |   |   |   |       summary.json
|   |   |   |   |       
|   |   |   |   +---damaged_case
|   |   |   |   |       000.png
|   |   |   |   |       000.txt
|   |   |   |   |       001.png
|   |   |   |   |       001.txt
|   |   |   |   |       002.png
|   |   |   |   |       002.txt
|   |   |   |   |       003.png
|   |   |   |   |       003.txt
|   |   |   |   |       004.png
|   |   |   |   |       004.txt
|   |   |   |   |       005.png
|   |   |   |   |       005.txt
|   |   |   |   |       006.png
|   |   |   |   |       006.txt
|   |   |   |   |       007.png
|   |   |   |   |       007.txt
|   |   |   |   |       008.png
|   |   |   |   |       008.txt
|   |   |   |   |       009.png
|   |   |   |   |       009.txt
|   |   |   |   |       summary.json
|   |   |   |   |       
|   |   |   |   +---good
|   |   |   |   |       000.png
|   |   |   |   |       000.txt
|   |   |   |   |       001.png
|   |   |   |   |       001.txt
|   |   |   |   |       002.png
|   |   |   |   |       002.txt
|   |   |   |   |       003.png
|   |   |   |   |       003.txt
|   |   |   |   |       004.png
|   |   |   |   |       004.txt
|   |   |   |   |       005.png
|   |   |   |   |       005.txt
|   |   |   |   |       006.png
|   |   |   |   |       006.txt
|   |   |   |   |       007.png
|   |   |   |   |       007.txt
|   |   |   |   |       008.png
|   |   |   |   |       008.txt
|   |   |   |   |       009.png
|   |   |   |   |       009.txt
|   |   |   |   |       010.png
|   |   |   |   |       010.txt
|   |   |   |   |       011.png
|   |   |   |   |       011.txt
|   |   |   |   |       012.png
|   |   |   |   |       012.txt
|   |   |   |   |       013.png
|   |   |   |   |       013.txt
|   |   |   |   |       014.png
|   |   |   |   |       014.txt
|   |   |   |   |       015.png
|   |   |   |   |       015.txt
|   |   |   |   |       016.png
|   |   |   |   |       016.txt
|   |   |   |   |       017.png
|   |   |   |   |       017.txt
|   |   |   |   |       018.png
|   |   |   |   |       018.txt
|   |   |   |   |       019.png
|   |   |   |   |       019.txt
|   |   |   |   |       020.png
|   |   |   |   |       020.txt
|   |   |   |   |       021.png
|   |   |   |   |       021.txt
|   |   |   |   |       022.png
|   |   |   |   |       022.txt
|   |   |   |   |       023.png
|   |   |   |   |       023.txt
|   |   |   |   |       024.png
|   |   |   |   |       024.txt
|   |   |   |   |       025.png
|   |   |   |   |       025.txt
|   |   |   |   |       026.png
|   |   |   |   |       026.txt
|   |   |   |   |       027.png
|   |   |   |   |       027.txt
|   |   |   |   |       028.png
|   |   |   |   |       028.txt
|   |   |   |   |       029.png
|   |   |   |   |       029.txt
|   |   |   |   |       030.png
|   |   |   |   |       030.txt
|   |   |   |   |       031.png
|   |   |   |   |       031.txt
|   |   |   |   |       032.png
|   |   |   |   |       032.txt
|   |   |   |   |       033.png
|   |   |   |   |       033.txt
|   |   |   |   |       034.png
|   |   |   |   |       034.txt
|   |   |   |   |       035.png
|   |   |   |   |       035.txt
|   |   |   |   |       036.png
|   |   |   |   |       036.txt
|   |   |   |   |       037.png
|   |   |   |   |       037.txt
|   |   |   |   |       038.png
|   |   |   |   |       038.txt
|   |   |   |   |       039.png
|   |   |   |   |       039.txt
|   |   |   |   |       040.png
|   |   |   |   |       040.txt
|   |   |   |   |       041.png
|   |   |   |   |       041.txt
|   |   |   |   |       042.png
|   |   |   |   |       042.txt
|   |   |   |   |       043.png
|   |   |   |   |       043.txt
|   |   |   |   |       044.png
|   |   |   |   |       044.txt
|   |   |   |   |       045.png
|   |   |   |   |       045.txt
|   |   |   |   |       046.png
|   |   |   |   |       046.txt
|   |   |   |   |       047.png
|   |   |   |   |       047.txt
|   |   |   |   |       048.png
|   |   |   |   |       048.txt
|   |   |   |   |       049.png
|   |   |   |   |       049.txt
|   |   |   |   |       050.png
|   |   |   |   |       050.txt
|   |   |   |   |       051.png
|   |   |   |   |       051.txt
|   |   |   |   |       052.png
|   |   |   |   |       052.txt
|   |   |   |   |       053.png
|   |   |   |   |       053.txt
|   |   |   |   |       054.png
|   |   |   |   |       054.txt
|   |   |   |   |       055.png
|   |   |   |   |       055.txt
|   |   |   |   |       056.png
|   |   |   |   |       056.txt
|   |   |   |   |       057.png
|   |   |   |   |       057.txt
|   |   |   |   |       058.png
|   |   |   |   |       058.txt
|   |   |   |   |       059.png
|   |   |   |   |       059.txt
|   |   |   |   |       summary.json
|   |   |   |   |       
|   |   |   |   \---misplaced
|   |   |   |           000.png
|   |   |   |           000.txt
|   |   |   |           001.png
|   |   |   |           001.txt
|   |   |   |           002.png
|   |   |   |           002.txt
|   |   |   |           003.png
|   |   |   |           003.txt
|   |   |   |           004.png
|   |   |   |           004.txt
|   |   |   |           005.png
|   |   |   |           005.txt
|   |   |   |           006.png
|   |   |   |           006.txt
|   |   |   |           007.png
|   |   |   |           007.txt
|   |   |   |           008.png
|   |   |   |           008.txt
|   |   |   |           009.png
|   |   |   |           009.txt
|   |   |   |           summary.json
|   |   |   |           
|   |   |   \---train
|   |   |       \---good
|   |   |               000.png
|   |   |               000.txt
|   |   |               001.png
|   |   |               001.txt
|   |   |               002.png
|   |   |               002.txt
|   |   |               003.png
|   |   |               003.txt
|   |   |               004.png
|   |   |               004.txt
|   |   |               005.png
|   |   |               005.txt
|   |   |               006.png
|   |   |               006.txt
|   |   |               007.png
|   |   |               007.txt
|   |   |               008.png
|   |   |               008.txt
|   |   |               009.png
|   |   |               009.txt
|   |   |               010.png
|   |   |               010.txt
|   |   |               011.png
|   |   |               011.txt
|   |   |               012.png
|   |   |               012.txt
|   |   |               013.png
|   |   |               013.txt
|   |   |               014.png
|   |   |               014.txt
|   |   |               015.png
|   |   |               015.txt
|   |   |               016.png
|   |   |               016.txt
|   |   |               017.png
|   |   |               017.txt
|   |   |               018.png
|   |   |               018.txt
|   |   |               019.png
|   |   |               019.txt
|   |   |               020.png
|   |   |               020.txt
|   |   |               021.png
|   |   |               021.txt
|   |   |               022.png
|   |   |               022.txt
|   |   |               023.png
|   |   |               023.txt
|   |   |               024.png
|   |   |               024.txt
|   |   |               025.png
|   |   |               025.txt
|   |   |               026.png
|   |   |               026.txt
|   |   |               027.png
|   |   |               027.txt
|   |   |               028.png
|   |   |               028.txt
|   |   |               029.png
|   |   |               029.txt
|   |   |               030.png
|   |   |               030.txt
|   |   |               031.png
|   |   |               031.txt
|   |   |               032.png
|   |   |               032.txt
|   |   |               033.png
|   |   |               033.txt
|   |   |               034.png
|   |   |               034.txt
|   |   |               035.png
|   |   |               035.txt
|   |   |               036.png
|   |   |               036.txt
|   |   |               037.png
|   |   |               037.txt
|   |   |               038.png
|   |   |               038.txt
|   |   |               039.png
|   |   |               039.txt
|   |   |               040.png
|   |   |               040.txt
|   |   |               041.png
|   |   |               041.txt
|   |   |               042.png
|   |   |               042.txt
|   |   |               043.png
|   |   |               043.txt
|   |   |               044.png
|   |   |               044.txt
|   |   |               045.png
|   |   |               045.txt
|   |   |               046.png
|   |   |               046.txt
|   |   |               047.png
|   |   |               047.txt
|   |   |               048.png
|   |   |               048.txt
|   |   |               049.png
|   |   |               049.txt
|   |   |               050.png
|   |   |               050.txt
|   |   |               051.png
|   |   |               051.txt
|   |   |               052.png
|   |   |               052.txt
|   |   |               053.png
|   |   |               053.txt
|   |   |               054.png
|   |   |               054.txt
|   |   |               055.png
|   |   |               055.txt
|   |   |               056.png
|   |   |               056.txt
|   |   |               057.png
|   |   |               057.txt
|   |   |               058.png
|   |   |               058.txt
|   |   |               059.png
|   |   |               059.txt
|   |   |               060.png
|   |   |               060.txt
|   |   |               061.png
|   |   |               061.txt
|   |   |               062.png
|   |   |               062.txt
|   |   |               063.png
|   |   |               063.txt
|   |   |               064.png
|   |   |               064.txt
|   |   |               065.png
|   |   |               065.txt
|   |   |               066.png
|   |   |               066.txt
|   |   |               067.png
|   |   |               067.txt
|   |   |               068.png
|   |   |               068.txt
|   |   |               069.png
|   |   |               069.txt
|   |   |               070.png
|   |   |               070.txt
|   |   |               071.png
|   |   |               071.txt
|   |   |               072.png
|   |   |               072.txt
|   |   |               073.png
|   |   |               073.txt
|   |   |               074.png
|   |   |               074.txt
|   |   |               075.png
|   |   |               075.txt
|   |   |               076.png
|   |   |               076.txt
|   |   |               077.png
|   |   |               077.txt
|   |   |               078.png
|   |   |               078.txt
|   |   |               079.png
|   |   |               079.txt
|   |   |               080.png
|   |   |               080.txt
|   |   |               081.png
|   |   |               081.txt
|   |   |               082.png
|   |   |               082.txt
|   |   |               083.png
|   |   |               083.txt
|   |   |               084.png
|   |   |               084.txt
|   |   |               085.png
|   |   |               085.txt
|   |   |               086.png
|   |   |               086.txt
|   |   |               087.png
|   |   |               087.txt
|   |   |               088.png
|   |   |               088.txt
|   |   |               089.png
|   |   |               089.txt
|   |   |               090.png
|   |   |               090.txt
|   |   |               091.png
|   |   |               091.txt
|   |   |               092.png
|   |   |               092.txt
|   |   |               093.png
|   |   |               093.txt
|   |   |               094.png
|   |   |               094.txt
|   |   |               095.png
|   |   |               095.txt
|   |   |               096.png
|   |   |               096.txt
|   |   |               097.png
|   |   |               097.txt
|   |   |               098.png
|   |   |               098.txt
|   |   |               099.png
|   |   |               099.txt
|   |   |               100.png
|   |   |               100.txt
|   |   |               101.png
|   |   |               101.txt
|   |   |               102.png
|   |   |               102.txt
|   |   |               103.png
|   |   |               103.txt
|   |   |               104.png
|   |   |               104.txt
|   |   |               105.png
|   |   |               105.txt
|   |   |               106.png
|   |   |               106.txt
|   |   |               107.png
|   |   |               107.txt
|   |   |               108.png
|   |   |               108.txt
|   |   |               109.png
|   |   |               109.txt
|   |   |               110.png
|   |   |               110.txt
|   |   |               111.png
|   |   |               111.txt
|   |   |               112.png
|   |   |               112.txt
|   |   |               113.png
|   |   |               113.txt
|   |   |               114.png
|   |   |               114.txt
|   |   |               115.png
|   |   |               115.txt
|   |   |               116.png
|   |   |               116.txt
|   |   |               117.png
|   |   |               117.txt
|   |   |               118.png
|   |   |               118.txt
|   |   |               119.png
|   |   |               119.txt
|   |   |               120.png
|   |   |               120.txt
|   |   |               121.png
|   |   |               121.txt
|   |   |               122.png
|   |   |               122.txt
|   |   |               123.png
|   |   |               123.txt
|   |   |               124.png
|   |   |               124.txt
|   |   |               125.png
|   |   |               125.txt
|   |   |               126.png
|   |   |               126.txt
|   |   |               127.png
|   |   |               127.txt
|   |   |               128.png
|   |   |               128.txt
|   |   |               129.png
|   |   |               129.txt
|   |   |               130.png
|   |   |               130.txt
|   |   |               131.png
|   |   |               131.txt
|   |   |               132.png
|   |   |               132.txt
|   |   |               133.png
|   |   |               133.txt
|   |   |               134.png
|   |   |               134.txt
|   |   |               135.png
|   |   |               135.txt
|   |   |               136.png
|   |   |               136.txt
|   |   |               137.png
|   |   |               137.txt
|   |   |               138.png
|   |   |               138.txt
|   |   |               139.png
|   |   |               139.txt
|   |   |               140.png
|   |   |               140.txt
|   |   |               141.png
|   |   |               141.txt
|   |   |               142.png
|   |   |               142.txt
|   |   |               143.png
|   |   |               143.txt
|   |   |               144.png
|   |   |               144.txt
|   |   |               145.png
|   |   |               145.txt
|   |   |               146.png
|   |   |               146.txt
|   |   |               147.png
|   |   |               147.txt
|   |   |               148.png
|   |   |               148.txt
|   |   |               149.png
|   |   |               149.txt
|   |   |               150.png
|   |   |               150.txt
|   |   |               151.png
|   |   |               151.txt
|   |   |               152.png
|   |   |               152.txt
|   |   |               153.png
|   |   |               153.txt
|   |   |               154.png
|   |   |               154.txt
|   |   |               155.png
|   |   |               155.txt
|   |   |               156.png
|   |   |               156.txt
|   |   |               157.png
|   |   |               157.txt
|   |   |               158.png
|   |   |               158.txt
|   |   |               159.png
|   |   |               159.txt
|   |   |               160.png
|   |   |               160.txt
|   |   |               161.png
|   |   |               161.txt
|   |   |               162.png
|   |   |               162.txt
|   |   |               163.png
|   |   |               163.txt
|   |   |               164.png
|   |   |               164.txt
|   |   |               165.png
|   |   |               165.txt
|   |   |               166.png
|   |   |               166.txt
|   |   |               167.png
|   |   |               167.txt
|   |   |               168.png
|   |   |               168.txt
|   |   |               169.png
|   |   |               169.txt
|   |   |               170.png
|   |   |               170.txt
|   |   |               171.png
|   |   |               171.txt
|   |   |               172.png
|   |   |               172.txt
|   |   |               173.png
|   |   |               173.txt
|   |   |               174.png
|   |   |               174.txt
|   |   |               175.png
|   |   |               175.txt
|   |   |               176.png
|   |   |               176.txt
|   |   |               177.png
|   |   |               177.txt
|   |   |               178.png
|   |   |               178.txt
|   |   |               179.png
|   |   |               179.txt
|   |   |               180.png
|   |   |               180.txt
|   |   |               181.png
|   |   |               181.txt
|   |   |               182.png
|   |   |               182.txt
|   |   |               183.png
|   |   |               183.txt
|   |   |               184.png
|   |   |               184.txt
|   |   |               185.png
|   |   |               185.txt
|   |   |               186.png
|   |   |               186.txt
|   |   |               187.png
|   |   |               187.txt
|   |   |               188.png
|   |   |               188.txt
|   |   |               189.png
|   |   |               189.txt
|   |   |               190.png
|   |   |               190.txt
|   |   |               191.png
|   |   |               191.txt
|   |   |               192.png
|   |   |               192.txt
|   |   |               193.png
|   |   |               193.txt
|   |   |               194.png
|   |   |               194.txt
|   |   |               195.png
|   |   |               195.txt
|   |   |               196.png
|   |   |               196.txt
|   |   |               197.png
|   |   |               197.txt
|   |   |               198.png
|   |   |               198.txt
|   |   |               199.png
|   |   |               199.txt
|   |   |               200.png
|   |   |               200.txt
|   |   |               201.png
|   |   |               201.txt
|   |   |               202.png
|   |   |               202.txt
|   |   |               203.png
|   |   |               203.txt
|   |   |               204.png
|   |   |               204.txt
|   |   |               205.png
|   |   |               205.txt
|   |   |               206.png
|   |   |               206.txt
|   |   |               207.png
|   |   |               207.txt
|   |   |               208.png
|   |   |               208.txt
|   |   |               209.png
|   |   |               209.txt
|   |   |               210.png
|   |   |               210.txt
|   |   |               211.png
|   |   |               211.txt
|   |   |               212.png
|   |   |               212.txt
|   |   |               summary.json
|   |   |               
|   |   +---wood
|   |   |   |   license.txt
|   |   |   |   normal_captions_index.json
|   |   |   |   readme.txt
|   |   |   |   
|   |   |   +---ground_truth
|   |   |   |   +---color
|   |   |   |   |       000_mask.png
|   |   |   |   |       001_mask.png
|   |   |   |   |       002_mask.png
|   |   |   |   |       003_mask.png
|   |   |   |   |       004_mask.png
|   |   |   |   |       005_mask.png
|   |   |   |   |       006_mask.png
|   |   |   |   |       007_mask.png
|   |   |   |   |       
|   |   |   |   +---combined
|   |   |   |   |       000_mask.png
|   |   |   |   |       001_mask.png
|   |   |   |   |       002_mask.png
|   |   |   |   |       003_mask.png
|   |   |   |   |       004_mask.png
|   |   |   |   |       005_mask.png
|   |   |   |   |       006_mask.png
|   |   |   |   |       007_mask.png
|   |   |   |   |       008_mask.png
|   |   |   |   |       009_mask.png
|   |   |   |   |       010_mask.png
|   |   |   |   |       
|   |   |   |   +---hole
|   |   |   |   |       000_mask.png
|   |   |   |   |       001_mask.png
|   |   |   |   |       002_mask.png
|   |   |   |   |       003_mask.png
|   |   |   |   |       004_mask.png
|   |   |   |   |       005_mask.png
|   |   |   |   |       006_mask.png
|   |   |   |   |       007_mask.png
|   |   |   |   |       008_mask.png
|   |   |   |   |       009_mask.png
|   |   |   |   |       
|   |   |   |   +---liquid
|   |   |   |   |       000_mask.png
|   |   |   |   |       001_mask.png
|   |   |   |   |       002_mask.png
|   |   |   |   |       003_mask.png
|   |   |   |   |       004_mask.png
|   |   |   |   |       005_mask.png
|   |   |   |   |       006_mask.png
|   |   |   |   |       007_mask.png
|   |   |   |   |       008_mask.png
|   |   |   |   |       009_mask.png
|   |   |   |   |       
|   |   |   |   \---scratch
|   |   |   |           000_mask.png
|   |   |   |           001_mask.png
|   |   |   |           002_mask.png
|   |   |   |           003_mask.png
|   |   |   |           004_mask.png
|   |   |   |           005_mask.png
|   |   |   |           006_mask.png
|   |   |   |           007_mask.png
|   |   |   |           008_mask.png
|   |   |   |           009_mask.png
|   |   |   |           010_mask.png
|   |   |   |           011_mask.png
|   |   |   |           012_mask.png
|   |   |   |           013_mask.png
|   |   |   |           014_mask.png
|   |   |   |           015_mask.png
|   |   |   |           016_mask.png
|   |   |   |           017_mask.png
|   |   |   |           018_mask.png
|   |   |   |           019_mask.png
|   |   |   |           020_mask.png
|   |   |   |           
|   |   |   +---test
|   |   |   |   +---color
|   |   |   |   |       000.png
|   |   |   |   |       000.txt
|   |   |   |   |       001.png
|   |   |   |   |       001.txt
|   |   |   |   |       002.png
|   |   |   |   |       002.txt
|   |   |   |   |       003.png
|   |   |   |   |       003.txt
|   |   |   |   |       004.png
|   |   |   |   |       004.txt
|   |   |   |   |       005.png
|   |   |   |   |       005.txt
|   |   |   |   |       006.png
|   |   |   |   |       006.txt
|   |   |   |   |       007.png
|   |   |   |   |       007.txt
|   |   |   |   |       summary.json
|   |   |   |   |       
|   |   |   |   +---combined
|   |   |   |   |       000.png
|   |   |   |   |       000.txt
|   |   |   |   |       001.png
|   |   |   |   |       001.txt
|   |   |   |   |       002.png
|   |   |   |   |       002.txt
|   |   |   |   |       003.png
|   |   |   |   |       003.txt
|   |   |   |   |       004.png
|   |   |   |   |       004.txt
|   |   |   |   |       005.png
|   |   |   |   |       005.txt
|   |   |   |   |       006.png
|   |   |   |   |       006.txt
|   |   |   |   |       007.png
|   |   |   |   |       007.txt
|   |   |   |   |       008.png
|   |   |   |   |       008.txt
|   |   |   |   |       009.png
|   |   |   |   |       009.txt
|   |   |   |   |       010.png
|   |   |   |   |       010.txt
|   |   |   |   |       summary.json
|   |   |   |   |       
|   |   |   |   +---good
|   |   |   |   |       000.png
|   |   |   |   |       000.txt
|   |   |   |   |       001.png
|   |   |   |   |       001.txt
|   |   |   |   |       002.png
|   |   |   |   |       002.txt
|   |   |   |   |       003.png
|   |   |   |   |       003.txt
|   |   |   |   |       004.png
|   |   |   |   |       004.txt
|   |   |   |   |       005.png
|   |   |   |   |       005.txt
|   |   |   |   |       006.png
|   |   |   |   |       006.txt
|   |   |   |   |       007.png
|   |   |   |   |       007.txt
|   |   |   |   |       008.png
|   |   |   |   |       008.txt
|   |   |   |   |       009.png
|   |   |   |   |       009.txt
|   |   |   |   |       010.png
|   |   |   |   |       010.txt
|   |   |   |   |       011.png
|   |   |   |   |       011.txt
|   |   |   |   |       012.png
|   |   |   |   |       012.txt
|   |   |   |   |       013.png
|   |   |   |   |       013.txt
|   |   |   |   |       014.png
|   |   |   |   |       014.txt
|   |   |   |   |       015.png
|   |   |   |   |       015.txt
|   |   |   |   |       016.png
|   |   |   |   |       016.txt
|   |   |   |   |       017.png
|   |   |   |   |       017.txt
|   |   |   |   |       018.png
|   |   |   |   |       018.txt
|   |   |   |   |       summary.json
|   |   |   |   |       
|   |   |   |   +---hole
|   |   |   |   |       000.png
|   |   |   |   |       000.txt
|   |   |   |   |       001.png
|   |   |   |   |       001.txt
|   |   |   |   |       002.png
|   |   |   |   |       002.txt
|   |   |   |   |       003.png
|   |   |   |   |       003.txt
|   |   |   |   |       004.png
|   |   |   |   |       004.txt
|   |   |   |   |       005.png
|   |   |   |   |       005.txt
|   |   |   |   |       006.png
|   |   |   |   |       006.txt
|   |   |   |   |       007.png
|   |   |   |   |       007.txt
|   |   |   |   |       008.png
|   |   |   |   |       008.txt
|   |   |   |   |       009.png
|   |   |   |   |       009.txt
|   |   |   |   |       summary.json
|   |   |   |   |       
|   |   |   |   +---liquid
|   |   |   |   |       000.png
|   |   |   |   |       000.txt
|   |   |   |   |       001.png
|   |   |   |   |       001.txt
|   |   |   |   |       002.png
|   |   |   |   |       002.txt
|   |   |   |   |       003.png
|   |   |   |   |       003.txt
|   |   |   |   |       004.png
|   |   |   |   |       004.txt
|   |   |   |   |       005.png
|   |   |   |   |       005.txt
|   |   |   |   |       006.png
|   |   |   |   |       006.txt
|   |   |   |   |       007.png
|   |   |   |   |       007.txt
|   |   |   |   |       008.png
|   |   |   |   |       008.txt
|   |   |   |   |       009.png
|   |   |   |   |       009.txt
|   |   |   |   |       summary.json
|   |   |   |   |       
|   |   |   |   \---scratch
|   |   |   |           000.png
|   |   |   |           000.txt
|   |   |   |           001.png
|   |   |   |           001.txt
|   |   |   |           002.png
|   |   |   |           002.txt
|   |   |   |           003.png
|   |   |   |           003.txt
|   |   |   |           004.png
|   |   |   |           004.txt
|   |   |   |           005.png
|   |   |   |           005.txt
|   |   |   |           006.png
|   |   |   |           006.txt
|   |   |   |           007.png
|   |   |   |           007.txt
|   |   |   |           008.png
|   |   |   |           008.txt
|   |   |   |           009.png
|   |   |   |           009.txt
|   |   |   |           010.png
|   |   |   |           010.txt
|   |   |   |           011.png
|   |   |   |           011.txt
|   |   |   |           012.png
|   |   |   |           012.txt
|   |   |   |           013.png
|   |   |   |           013.txt
|   |   |   |           014.png
|   |   |   |           014.txt
|   |   |   |           015.png
|   |   |   |           015.txt
|   |   |   |           016.png
|   |   |   |           016.txt
|   |   |   |           017.png
|   |   |   |           017.txt
|   |   |   |           018.png
|   |   |   |           018.txt
|   |   |   |           019.png
|   |   |   |           019.txt
|   |   |   |           020.png
|   |   |   |           020.txt
|   |   |   |           summary.json
|   |   |   |           
|   |   |   \---train
|   |   |       \---good
|   |   |               000.png
|   |   |               000.txt
|   |   |               001.png
|   |   |               001.txt
|   |   |               002.png
|   |   |               002.txt
|   |   |               003.png
|   |   |               003.txt
|   |   |               004.png
|   |   |               004.txt
|   |   |               005.png
|   |   |               005.txt
|   |   |               006.png
|   |   |               006.txt
|   |   |               007.png
|   |   |               007.txt
|   |   |               008.png
|   |   |               008.txt
|   |   |               009.png
|   |   |               009.txt
|   |   |               010.png
|   |   |               010.txt
|   |   |               011.png
|   |   |               011.txt
|   |   |               012.png
|   |   |               012.txt
|   |   |               013.png
|   |   |               013.txt
|   |   |               014.png
|   |   |               014.txt
|   |   |               015.png
|   |   |               015.txt
|   |   |               016.png
|   |   |               016.txt
|   |   |               017.png
|   |   |               017.txt
|   |   |               018.png
|   |   |               018.txt
|   |   |               019.png
|   |   |               019.txt
|   |   |               020.png
|   |   |               020.txt
|   |   |               021.png
|   |   |               021.txt
|   |   |               022.png
|   |   |               022.txt
|   |   |               023.png
|   |   |               023.txt
|   |   |               024.png
|   |   |               024.txt
|   |   |               025.png
|   |   |               025.txt
|   |   |               026.png
|   |   |               026.txt
|   |   |               027.png
|   |   |               027.txt
|   |   |               028.png
|   |   |               028.txt
|   |   |               029.png
|   |   |               029.txt
|   |   |               030.png
|   |   |               030.txt
|   |   |               031.png
|   |   |               031.txt
|   |   |               032.png
|   |   |               032.txt
|   |   |               033.png
|   |   |               033.txt
|   |   |               034.png
|   |   |               034.txt
|   |   |               035.png
|   |   |               035.txt
|   |   |               036.png
|   |   |               036.txt
|   |   |               037.png
|   |   |               037.txt
|   |   |               038.png
|   |   |               038.txt
|   |   |               039.png
|   |   |               039.txt
|   |   |               040.png
|   |   |               040.txt
|   |   |               041.png
|   |   |               041.txt
|   |   |               042.png
|   |   |               042.txt
|   |   |               043.png
|   |   |               043.txt
|   |   |               044.png
|   |   |               044.txt
|   |   |               045.png
|   |   |               045.txt
|   |   |               046.png
|   |   |               046.txt
|   |   |               047.png
|   |   |               047.txt
|   |   |               048.png
|   |   |               048.txt
|   |   |               049.png
|   |   |               049.txt
|   |   |               050.png
|   |   |               050.txt
|   |   |               051.png
|   |   |               051.txt
|   |   |               052.png
|   |   |               052.txt
|   |   |               053.png
|   |   |               053.txt
|   |   |               054.png
|   |   |               054.txt
|   |   |               055.png
|   |   |               055.txt
|   |   |               056.png
|   |   |               056.txt
|   |   |               057.png
|   |   |               057.txt
|   |   |               058.png
|   |   |               058.txt
|   |   |               059.png
|   |   |               059.txt
|   |   |               060.png
|   |   |               060.txt
|   |   |               061.png
|   |   |               061.txt
|   |   |               062.png
|   |   |               062.txt
|   |   |               063.png
|   |   |               063.txt
|   |   |               064.png
|   |   |               064.txt
|   |   |               065.png
|   |   |               065.txt
|   |   |               066.png
|   |   |               066.txt
|   |   |               067.png
|   |   |               067.txt
|   |   |               068.png
|   |   |               068.txt
|   |   |               069.png
|   |   |               069.txt
|   |   |               070.png
|   |   |               070.txt
|   |   |               071.png
|   |   |               071.txt
|   |   |               072.png
|   |   |               072.txt
|   |   |               073.png
|   |   |               073.txt
|   |   |               074.png
|   |   |               074.txt
|   |   |               075.png
|   |   |               075.txt
|   |   |               076.png
|   |   |               076.txt
|   |   |               077.png
|   |   |               078.png
|   |   |               078.txt
|   |   |               079.png
|   |   |               079.txt
|   |   |               080.png
|   |   |               080.txt
|   |   |               081.png
|   |   |               081.txt
|   |   |               082.png
|   |   |               082.txt
|   |   |               083.png
|   |   |               083.txt
|   |   |               084.png
|   |   |               084.txt
|   |   |               085.png
|   |   |               085.txt
|   |   |               086.png
|   |   |               086.txt
|   |   |               087.png
|   |   |               087.txt
|   |   |               088.png
|   |   |               088.txt
|   |   |               089.png
|   |   |               089.txt
|   |   |               090.png
|   |   |               090.txt
|   |   |               091.png
|   |   |               091.txt
|   |   |               092.png
|   |   |               092.txt
|   |   |               093.png
|   |   |               093.txt
|   |   |               094.png
|   |   |               094.txt
|   |   |               095.png
|   |   |               095.txt
|   |   |               096.png
|   |   |               096.txt
|   |   |               097.png
|   |   |               097.txt
|   |   |               098.png
|   |   |               098.txt
|   |   |               099.png
|   |   |               099.txt
|   |   |               100.png
|   |   |               100.txt
|   |   |               101.png
|   |   |               101.txt
|   |   |               102.png
|   |   |               102.txt
|   |   |               103.png
|   |   |               103.txt
|   |   |               104.png
|   |   |               104.txt
|   |   |               105.png
|   |   |               105.txt
|   |   |               106.png
|   |   |               106.txt
|   |   |               107.png
|   |   |               107.txt
|   |   |               108.png
|   |   |               108.txt
|   |   |               109.png
|   |   |               109.txt
|   |   |               110.png
|   |   |               110.txt
|   |   |               111.png
|   |   |               111.txt
|   |   |               112.png
|   |   |               112.txt
|   |   |               113.png
|   |   |               113.txt
|   |   |               114.png
|   |   |               114.txt
|   |   |               115.png
|   |   |               115.txt
|   |   |               116.png
|   |   |               116.txt
|   |   |               117.png
|   |   |               117.txt
|   |   |               118.png
|   |   |               118.txt
|   |   |               119.png
|   |   |               119.txt
|   |   |               120.png
|   |   |               120.txt
|   |   |               121.png
|   |   |               121.txt
|   |   |               122.png
|   |   |               122.txt
|   |   |               123.png
|   |   |               123.txt
|   |   |               124.png
|   |   |               124.txt
|   |   |               125.png
|   |   |               125.txt
|   |   |               126.png
|   |   |               126.txt
|   |   |               127.png
|   |   |               127.txt
|   |   |               128.png
|   |   |               128.txt
|   |   |               129.png
|   |   |               129.txt
|   |   |               130.png
|   |   |               130.txt
|   |   |               131.png
|   |   |               131.txt
|   |   |               132.png
|   |   |               132.txt
|   |   |               133.png
|   |   |               133.txt
|   |   |               134.png
|   |   |               134.txt
|   |   |               135.png
|   |   |               135.txt
|   |   |               136.png
|   |   |               136.txt
|   |   |               137.png
|   |   |               137.txt
|   |   |               138.png
|   |   |               138.txt
|   |   |               139.png
|   |   |               139.txt
|   |   |               140.png
|   |   |               140.txt
|   |   |               141.png
|   |   |               141.txt
|   |   |               142.png
|   |   |               142.txt
|   |   |               143.png
|   |   |               143.txt
|   |   |               144.png
|   |   |               144.txt
|   |   |               145.png
|   |   |               145.txt
|   |   |               146.png
|   |   |               146.txt
|   |   |               147.png
|   |   |               147.txt
|   |   |               148.png
|   |   |               148.txt
|   |   |               149.png
|   |   |               149.txt
|   |   |               150.png
|   |   |               150.txt
|   |   |               151.png
|   |   |               151.txt
|   |   |               152.png
|   |   |               152.txt
|   |   |               153.png
|   |   |               153.txt
|   |   |               154.png
|   |   |               154.txt
|   |   |               155.png
|   |   |               155.txt
|   |   |               156.png
|   |   |               156.txt
|   |   |               157.png
|   |   |               157.txt
|   |   |               158.png
|   |   |               158.txt
|   |   |               159.png
|   |   |               159.txt
|   |   |               160.png
|   |   |               160.txt
|   |   |               161.png
|   |   |               161.txt
|   |   |               162.png
|   |   |               162.txt
|   |   |               163.png
|   |   |               163.txt
|   |   |               164.png
|   |   |               164.txt
|   |   |               165.png
|   |   |               165.txt
|   |   |               166.png
|   |   |               166.txt
|   |   |               167.png
|   |   |               167.txt
|   |   |               168.png
|   |   |               168.txt
|   |   |               169.png
|   |   |               169.txt
|   |   |               170.png
|   |   |               170.txt
|   |   |               171.png
|   |   |               171.txt
|   |   |               172.png
|   |   |               172.txt
|   |   |               173.png
|   |   |               173.txt
|   |   |               174.png
|   |   |               174.txt
|   |   |               175.png
|   |   |               175.txt
|   |   |               176.png
|   |   |               176.txt
|   |   |               177.png
|   |   |               177.txt
|   |   |               178.png
|   |   |               178.txt
|   |   |               179.png
|   |   |               179.txt
|   |   |               180.png
|   |   |               180.txt
|   |   |               181.png
|   |   |               181.txt
|   |   |               182.png
|   |   |               182.txt
|   |   |               183.png
|   |   |               183.txt
|   |   |               184.png
|   |   |               184.txt
|   |   |               185.png
|   |   |               185.txt
|   |   |               186.png
|   |   |               186.txt
|   |   |               187.png
|   |   |               187.txt
|   |   |               188.png
|   |   |               188.txt
|   |   |               189.png
|   |   |               189.txt
|   |   |               190.png
|   |   |               190.txt
|   |   |               191.png
|   |   |               191.txt
|   |   |               192.png
|   |   |               192.txt
|   |   |               193.png
|   |   |               193.txt
|   |   |               194.png
|   |   |               194.txt
|   |   |               195.png
|   |   |               195.txt
|   |   |               196.png
|   |   |               196.txt
|   |   |               197.png
|   |   |               197.txt
|   |   |               198.png
|   |   |               198.txt
|   |   |               199.png
|   |   |               199.txt
|   |   |               200.png
|   |   |               200.txt
|   |   |               201.png
|   |   |               201.txt
|   |   |               202.png
|   |   |               202.txt
|   |   |               203.png
|   |   |               203.txt
|   |   |               204.png
|   |   |               204.txt
|   |   |               205.png
|   |   |               205.txt
|   |   |               206.png
|   |   |               206.txt
|   |   |               207.png
|   |   |               207.txt
|   |   |               208.png
|   |   |               208.txt
|   |   |               209.png
|   |   |               209.txt
|   |   |               210.png
|   |   |               210.txt
|   |   |               211.png
|   |   |               211.txt
|   |   |               212.png
|   |   |               212.txt
|   |   |               213.png
|   |   |               213.txt
|   |   |               214.png
|   |   |               214.txt
|   |   |               215.png
|   |   |               215.txt
|   |   |               216.png
|   |   |               216.txt
|   |   |               217.png
|   |   |               217.txt
|   |   |               218.png
|   |   |               218.txt
|   |   |               219.png
|   |   |               219.txt
|   |   |               220.png
|   |   |               220.txt
|   |   |               221.png
|   |   |               221.txt
|   |   |               222.png
|   |   |               222.txt
|   |   |               223.png
|   |   |               223.txt
|   |   |               224.png
|   |   |               224.txt
|   |   |               225.png
|   |   |               225.txt
|   |   |               226.png
|   |   |               226.txt
|   |   |               227.png
|   |   |               227.txt
|   |   |               228.png
|   |   |               228.txt
|   |   |               229.png
|   |   |               229.txt
|   |   |               230.png
|   |   |               230.txt
|   |   |               231.png
|   |   |               231.txt
|   |   |               232.png
|   |   |               232.txt
|   |   |               233.png
|   |   |               233.txt
|   |   |               234.png
|   |   |               234.txt
|   |   |               235.png
|   |   |               235.txt
|   |   |               236.png
|   |   |               236.txt
|   |   |               237.png
|   |   |               237.txt
|   |   |               238.png
|   |   |               238.txt
|   |   |               239.png
|   |   |               239.txt
|   |   |               240.png
|   |   |               240.txt
|   |   |               241.png
|   |   |               241.txt
|   |   |               242.png
|   |   |               242.txt
|   |   |               243.png
|   |   |               243.txt
|   |   |               244.png
|   |   |               244.txt
|   |   |               245.png
|   |   |               245.txt
|   |   |               246.png
|   |   |               246.txt
|   |   |               summary.json
|   |   |               
|   |   \---zipper
|   |       |   license.txt
|   |       |   normal_captions_index.json
|   |       |   readme.txt
|   |       |   
|   |       +---ground_truth
|   |       |   +---broken_teeth
|   |       |   |       000_mask.png
|   |       |   |       001_mask.png
|   |       |   |       002_mask.png
|   |       |   |       003_mask.png
|   |       |   |       004_mask.png
|   |       |   |       005_mask.png
|   |       |   |       006_mask.png
|   |       |   |       007_mask.png
|   |       |   |       008_mask.png
|   |       |   |       009_mask.png
|   |       |   |       010_mask.png
|   |       |   |       011_mask.png
|   |       |   |       012_mask.png
|   |       |   |       013_mask.png
|   |       |   |       014_mask.png
|   |       |   |       015_mask.png
|   |       |   |       016_mask.png
|   |       |   |       017_mask.png
|   |       |   |       018_mask.png
|   |       |   |       
|   |       |   +---combined
|   |       |   |       000_mask.png
|   |       |   |       001_mask.png
|   |       |   |       002_mask.png
|   |       |   |       003_mask.png
|   |       |   |       004_mask.png
|   |       |   |       005_mask.png
|   |       |   |       006_mask.png
|   |       |   |       007_mask.png
|   |       |   |       008_mask.png
|   |       |   |       009_mask.png
|   |       |   |       010_mask.png
|   |       |   |       011_mask.png
|   |       |   |       012_mask.png
|   |       |   |       013_mask.png
|   |       |   |       014_mask.png
|   |       |   |       015_mask.png
|   |       |   |       
|   |       |   +---fabric_border
|   |       |   |       000_mask.png
|   |       |   |       001_mask.png
|   |       |   |       002_mask.png
|   |       |   |       003_mask.png
|   |       |   |       004_mask.png
|   |       |   |       005_mask.png
|   |       |   |       006_mask.png
|   |       |   |       007_mask.png
|   |       |   |       008_mask.png
|   |       |   |       009_mask.png
|   |       |   |       010_mask.png
|   |       |   |       011_mask.png
|   |       |   |       012_mask.png
|   |       |   |       013_mask.png
|   |       |   |       014_mask.png
|   |       |   |       015_mask.png
|   |       |   |       016_mask.png
|   |       |   |       
|   |       |   +---fabric_interior
|   |       |   |       000_mask.png
|   |       |   |       001_mask.png
|   |       |   |       002_mask.png
|   |       |   |       003_mask.png
|   |       |   |       004_mask.png
|   |       |   |       005_mask.png
|   |       |   |       006_mask.png
|   |       |   |       007_mask.png
|   |       |   |       008_mask.png
|   |       |   |       009_mask.png
|   |       |   |       010_mask.png
|   |       |   |       011_mask.png
|   |       |   |       012_mask.png
|   |       |   |       013_mask.png
|   |       |   |       014_mask.png
|   |       |   |       015_mask.png
|   |       |   |       
|   |       |   +---rough
|   |       |   |       000_mask.png
|   |       |   |       001_mask.png
|   |       |   |       002_mask.png
|   |       |   |       003_mask.png
|   |       |   |       004_mask.png
|   |       |   |       005_mask.png
|   |       |   |       006_mask.png
|   |       |   |       007_mask.png
|   |       |   |       008_mask.png
|   |       |   |       009_mask.png
|   |       |   |       010_mask.png
|   |       |   |       011_mask.png
|   |       |   |       012_mask.png
|   |       |   |       013_mask.png
|   |       |   |       014_mask.png
|   |       |   |       015_mask.png
|   |       |   |       016_mask.png
|   |       |   |       
|   |       |   +---split_teeth
|   |       |   |       000_mask.png
|   |       |   |       001_mask.png
|   |       |   |       002_mask.png
|   |       |   |       003_mask.png
|   |       |   |       004_mask.png
|   |       |   |       005_mask.png
|   |       |   |       006_mask.png
|   |       |   |       007_mask.png
|   |       |   |       008_mask.png
|   |       |   |       009_mask.png
|   |       |   |       010_mask.png
|   |       |   |       011_mask.png
|   |       |   |       012_mask.png
|   |       |   |       013_mask.png
|   |       |   |       014_mask.png
|   |       |   |       015_mask.png
|   |       |   |       016_mask.png
|   |       |   |       017_mask.png
|   |       |   |       
|   |       |   \---squeezed_teeth
|   |       |           000_mask.png
|   |       |           001_mask.png
|   |       |           002_mask.png
|   |       |           003_mask.png
|   |       |           004_mask.png
|   |       |           005_mask.png
|   |       |           006_mask.png
|   |       |           007_mask.png
|   |       |           008_mask.png
|   |       |           009_mask.png
|   |       |           010_mask.png
|   |       |           011_mask.png
|   |       |           012_mask.png
|   |       |           013_mask.png
|   |       |           014_mask.png
|   |       |           015_mask.png
|   |       |           
|   |       +---test
|   |       |   +---broken_teeth
|   |       |   |       000.png
|   |       |   |       000.txt
|   |       |   |       001.png
|   |       |   |       001.txt
|   |       |   |       002.png
|   |       |   |       002.txt
|   |       |   |       003.png
|   |       |   |       003.txt
|   |       |   |       004.png
|   |       |   |       004.txt
|   |       |   |       005.png
|   |       |   |       005.txt
|   |       |   |       006.png
|   |       |   |       006.txt
|   |       |   |       007.png
|   |       |   |       007.txt
|   |       |   |       008.png
|   |       |   |       008.txt
|   |       |   |       009.png
|   |       |   |       009.txt
|   |       |   |       010.png
|   |       |   |       010.txt
|   |       |   |       011.png
|   |       |   |       011.txt
|   |       |   |       012.png
|   |       |   |       012.txt
|   |       |   |       013.png
|   |       |   |       013.txt
|   |       |   |       014.png
|   |       |   |       014.txt
|   |       |   |       015.png
|   |       |   |       015.txt
|   |       |   |       016.png
|   |       |   |       016.txt
|   |       |   |       017.png
|   |       |   |       017.txt
|   |       |   |       018.png
|   |       |   |       018.txt
|   |       |   |       summary.json
|   |       |   |       
|   |       |   +---combined
|   |       |   |       000.png
|   |       |   |       000.txt
|   |       |   |       001.png
|   |       |   |       001.txt
|   |       |   |       002.png
|   |       |   |       002.txt
|   |       |   |       003.png
|   |       |   |       003.txt
|   |       |   |       004.png
|   |       |   |       004.txt
|   |       |   |       005.png
|   |       |   |       005.txt
|   |       |   |       006.png
|   |       |   |       006.txt
|   |       |   |       007.png
|   |       |   |       007.txt
|   |       |   |       008.png
|   |       |   |       008.txt
|   |       |   |       009.png
|   |       |   |       009.txt
|   |       |   |       010.png
|   |       |   |       010.txt
|   |       |   |       011.png
|   |       |   |       011.txt
|   |       |   |       012.png
|   |       |   |       012.txt
|   |       |   |       013.png
|   |       |   |       013.txt
|   |       |   |       014.png
|   |       |   |       014.txt
|   |       |   |       015.png
|   |       |   |       015.txt
|   |       |   |       summary.json
|   |       |   |       
|   |       |   +---fabric_border
|   |       |   |       000.png
|   |       |   |       000.txt
|   |       |   |       001.png
|   |       |   |       001.txt
|   |       |   |       002.png
|   |       |   |       002.txt
|   |       |   |       003.png
|   |       |   |       003.txt
|   |       |   |       004.png
|   |       |   |       004.txt
|   |       |   |       005.png
|   |       |   |       005.txt
|   |       |   |       006.png
|   |       |   |       006.txt
|   |       |   |       007.png
|   |       |   |       007.txt
|   |       |   |       008.png
|   |       |   |       008.txt
|   |       |   |       009.png
|   |       |   |       009.txt
|   |       |   |       010.png
|   |       |   |       010.txt
|   |       |   |       011.png
|   |       |   |       011.txt
|   |       |   |       012.png
|   |       |   |       012.txt
|   |       |   |       013.png
|   |       |   |       013.txt
|   |       |   |       014.png
|   |       |   |       014.txt
|   |       |   |       015.png
|   |       |   |       015.txt
|   |       |   |       016.png
|   |       |   |       016.txt
|   |       |   |       summary.json
|   |       |   |       
|   |       |   +---fabric_interior
|   |       |   |       000.png
|   |       |   |       000.txt
|   |       |   |       001.png
|   |       |   |       001.txt
|   |       |   |       002.png
|   |       |   |       002.txt
|   |       |   |       003.png
|   |       |   |       003.txt
|   |       |   |       004.png
|   |       |   |       004.txt
|   |       |   |       005.png
|   |       |   |       005.txt
|   |       |   |       006.png
|   |       |   |       006.txt
|   |       |   |       007.png
|   |       |   |       007.txt
|   |       |   |       008.png
|   |       |   |       008.txt
|   |       |   |       009.png
|   |       |   |       009.txt
|   |       |   |       010.png
|   |       |   |       010.txt
|   |       |   |       011.png
|   |       |   |       011.txt
|   |       |   |       012.png
|   |       |   |       012.txt
|   |       |   |       013.png
|   |       |   |       013.txt
|   |       |   |       014.png
|   |       |   |       014.txt
|   |       |   |       015.png
|   |       |   |       015.txt
|   |       |   |       summary.json
|   |       |   |       
|   |       |   +---good
|   |       |   |       000.png
|   |       |   |       000.txt
|   |       |   |       001.png
|   |       |   |       001.txt
|   |       |   |       002.png
|   |       |   |       002.txt
|   |       |   |       003.png
|   |       |   |       003.txt
|   |       |   |       004.png
|   |       |   |       004.txt
|   |       |   |       005.png
|   |       |   |       005.txt
|   |       |   |       006.png
|   |       |   |       006.txt
|   |       |   |       007.png
|   |       |   |       007.txt
|   |       |   |       008.png
|   |       |   |       008.txt
|   |       |   |       009.png
|   |       |   |       009.txt
|   |       |   |       010.png
|   |       |   |       010.txt
|   |       |   |       011.png
|   |       |   |       011.txt
|   |       |   |       012.png
|   |       |   |       012.txt
|   |       |   |       013.png
|   |       |   |       013.txt
|   |       |   |       014.png
|   |       |   |       014.txt
|   |       |   |       015.png
|   |       |   |       015.txt
|   |       |   |       016.png
|   |       |   |       016.txt
|   |       |   |       017.png
|   |       |   |       017.txt
|   |       |   |       018.png
|   |       |   |       018.txt
|   |       |   |       019.png
|   |       |   |       019.txt
|   |       |   |       020.png
|   |       |   |       020.txt
|   |       |   |       021.png
|   |       |   |       021.txt
|   |       |   |       022.png
|   |       |   |       022.txt
|   |       |   |       023.png
|   |       |   |       023.txt
|   |       |   |       024.png
|   |       |   |       024.txt
|   |       |   |       025.png
|   |       |   |       025.txt
|   |       |   |       026.png
|   |       |   |       026.txt
|   |       |   |       027.png
|   |       |   |       027.txt
|   |       |   |       028.png
|   |       |   |       028.txt
|   |       |   |       029.png
|   |       |   |       029.txt
|   |       |   |       030.png
|   |       |   |       030.txt
|   |       |   |       031.png
|   |       |   |       031.txt
|   |       |   |       summary.json
|   |       |   |       
|   |       |   +---rough
|   |       |   |       000.png
|   |       |   |       000.txt
|   |       |   |       001.png
|   |       |   |       001.txt
|   |       |   |       002.png
|   |       |   |       002.txt
|   |       |   |       003.png
|   |       |   |       003.txt
|   |       |   |       004.png
|   |       |   |       004.txt
|   |       |   |       005.png
|   |       |   |       005.txt
|   |       |   |       006.png
|   |       |   |       006.txt
|   |       |   |       007.png
|   |       |   |       007.txt
|   |       |   |       008.png
|   |       |   |       008.txt
|   |       |   |       009.png
|   |       |   |       009.txt
|   |       |   |       010.png
|   |       |   |       010.txt
|   |       |   |       011.png
|   |       |   |       011.txt
|   |       |   |       012.png
|   |       |   |       012.txt
|   |       |   |       013.png
|   |       |   |       013.txt
|   |       |   |       014.png
|   |       |   |       014.txt
|   |       |   |       015.png
|   |       |   |       015.txt
|   |       |   |       016.png
|   |       |   |       016.txt
|   |       |   |       summary.json
|   |       |   |       
|   |       |   +---split_teeth
|   |       |   |       000.png
|   |       |   |       000.txt
|   |       |   |       001.png
|   |       |   |       001.txt
|   |       |   |       002.png
|   |       |   |       002.txt
|   |       |   |       003.png
|   |       |   |       003.txt
|   |       |   |       004.png
|   |       |   |       004.txt
|   |       |   |       005.png
|   |       |   |       005.txt
|   |       |   |       006.png
|   |       |   |       006.txt
|   |       |   |       007.png
|   |       |   |       007.txt
|   |       |   |       008.png
|   |       |   |       008.txt
|   |       |   |       009.png
|   |       |   |       009.txt
|   |       |   |       010.png
|   |       |   |       010.txt
|   |       |   |       011.png
|   |       |   |       011.txt
|   |       |   |       012.png
|   |       |   |       012.txt
|   |       |   |       013.png
|   |       |   |       013.txt
|   |       |   |       014.png
|   |       |   |       014.txt
|   |       |   |       015.png
|   |       |   |       015.txt
|   |       |   |       016.png
|   |       |   |       016.txt
|   |       |   |       017.png
|   |       |   |       017.txt
|   |       |   |       summary.json
|   |       |   |       
|   |       |   \---squeezed_teeth
|   |       |           000.png
|   |       |           000.txt
|   |       |           001.png
|   |       |           001.txt
|   |       |           002.png
|   |       |           002.txt
|   |       |           003.png
|   |       |           003.txt
|   |       |           004.png
|   |       |           004.txt
|   |       |           005.png
|   |       |           005.txt
|   |       |           006.png
|   |       |           006.txt
|   |       |           007.png
|   |       |           007.txt
|   |       |           008.png
|   |       |           008.txt
|   |       |           009.png
|   |       |           009.txt
|   |       |           010.png
|   |       |           010.txt
|   |       |           011.png
|   |       |           011.txt
|   |       |           012.png
|   |       |           012.txt
|   |       |           013.png
|   |       |           013.txt
|   |       |           014.png
|   |       |           014.txt
|   |       |           015.png
|   |       |           015.txt
|   |       |           summary.json
|   |       |           
|   |       \---train
|   |           \---good
|   |                   000.png
|   |                   000.txt
|   |                   001.png
|   |                   001.txt
|   |                   002.png
|   |                   002.txt
|   |                   003.png
|   |                   003.txt
|   |                   004.png
|   |                   004.txt
|   |                   005.png
|   |                   005.txt
|   |                   006.png
|   |                   006.txt
|   |                   007.png
|   |                   007.txt
|   |                   008.png
|   |                   008.txt
|   |                   009.png
|   |                   009.txt
|   |                   010.png
|   |                   010.txt
|   |                   011.png
|   |                   011.txt
|   |                   012.png
|   |                   012.txt
|   |                   013.png
|   |                   013.txt
|   |                   014.png
|   |                   014.txt
|   |                   015.png
|   |                   015.txt
|   |                   016.png
|   |                   016.txt
|   |                   017.png
|   |                   017.txt
|   |                   018.png
|   |                   018.txt
|   |                   019.png
|   |                   019.txt
|   |                   020.png
|   |                   020.txt
|   |                   021.png
|   |                   021.txt
|   |                   022.png
|   |                   022.txt
|   |                   023.png
|   |                   023.txt
|   |                   024.png
|   |                   024.txt
|   |                   025.png
|   |                   025.txt
|   |                   026.png
|   |                   026.txt
|   |                   027.png
|   |                   027.txt
|   |                   028.png
|   |                   028.txt
|   |                   029.png
|   |                   029.txt
|   |                   030.png
|   |                   030.txt
|   |                   031.png
|   |                   031.txt
|   |                   032.png
|   |                   032.txt
|   |                   033.png
|   |                   033.txt
|   |                   034.png
|   |                   034.txt
|   |                   035.png
|   |                   035.txt
|   |                   036.png
|   |                   036.txt
|   |                   037.png
|   |                   037.txt
|   |                   038.png
|   |                   038.txt
|   |                   039.png
|   |                   039.txt
|   |                   040.png
|   |                   040.txt
|   |                   041.png
|   |                   041.txt
|   |                   042.png
|   |                   042.txt
|   |                   043.png
|   |                   043.txt
|   |                   044.png
|   |                   044.txt
|   |                   045.png
|   |                   045.txt
|   |                   046.png
|   |                   046.txt
|   |                   047.png
|   |                   047.txt
|   |                   048.png
|   |                   048.txt
|   |                   049.png
|   |                   049.txt
|   |                   050.png
|   |                   050.txt
|   |                   051.png
|   |                   051.txt
|   |                   052.png
|   |                   052.txt
|   |                   053.png
|   |                   053.txt
|   |                   054.png
|   |                   054.txt
|   |                   055.png
|   |                   055.txt
|   |                   056.png
|   |                   056.txt
|   |                   057.png
|   |                   057.txt
|   |                   058.png
|   |                   058.txt
|   |                   059.png
|   |                   059.txt
|   |                   060.png
|   |                   060.txt
|   |                   061.png
|   |                   061.txt
|   |                   062.png
|   |                   062.txt
|   |                   063.png
|   |                   063.txt
|   |                   064.png
|   |                   064.txt
|   |                   065.png
|   |                   065.txt
|   |                   066.png
|   |                   066.txt
|   |                   067.png
|   |                   067.txt
|   |                   068.png
|   |                   068.txt
|   |                   069.png
|   |                   069.txt
|   |                   070.png
|   |                   070.txt
|   |                   071.png
|   |                   071.txt
|   |                   072.png
|   |                   072.txt
|   |                   073.png
|   |                   073.txt
|   |                   074.png
|   |                   074.txt
|   |                   075.png
|   |                   075.txt
|   |                   076.png
|   |                   076.txt
|   |                   077.png
|   |                   077.txt
|   |                   078.png
|   |                   078.txt
|   |                   079.png
|   |                   079.txt
|   |                   080.png
|   |                   080.txt
|   |                   081.png
|   |                   081.txt
|   |                   082.png
|   |                   082.txt
|   |                   083.png
|   |                   083.txt
|   |                   084.png
|   |                   084.txt
|   |                   085.png
|   |                   085.txt
|   |                   086.png
|   |                   086.txt
|   |                   087.png
|   |                   087.txt
|   |                   088.png
|   |                   088.txt
|   |                   089.png
|   |                   089.txt
|   |                   090.png
|   |                   090.txt
|   |                   091.png
|   |                   091.txt
|   |                   092.png
|   |                   092.txt
|   |                   093.png
|   |                   093.txt
|   |                   094.png
|   |                   094.txt
|   |                   095.png
|   |                   095.txt
|   |                   096.png
|   |                   096.txt
|   |                   097.png
|   |                   097.txt
|   |                   098.png
|   |                   098.txt
|   |                   099.png
|   |                   099.txt
|   |                   100.png
|   |                   100.txt
|   |                   101.png
|   |                   101.txt
|   |                   102.png
|   |                   102.txt
|   |                   103.png
|   |                   103.txt
|   |                   104.png
|   |                   104.txt
|   |                   105.png
|   |                   105.txt
|   |                   106.png
|   |                   106.txt
|   |                   107.png
|   |                   107.txt
|   |                   108.png
|   |                   108.txt
|   |                   109.png
|   |                   109.txt
|   |                   110.png
|   |                   110.txt
|   |                   111.png
|   |                   111.txt
|   |                   112.png
|   |                   112.txt
|   |                   113.png
|   |                   113.txt
|   |                   114.png
|   |                   114.txt
|   |                   115.png
|   |                   115.txt
|   |                   116.png
|   |                   116.txt
|   |                   117.png
|   |                   117.txt
|   |                   118.png
|   |                   118.txt
|   |                   119.png
|   |                   119.txt
|   |                   120.png
|   |                   120.txt
|   |                   121.png
|   |                   121.txt
|   |                   122.png
|   |                   122.txt
|   |                   123.png
|   |                   123.txt
|   |                   124.png
|   |                   124.txt
|   |                   125.png
|   |                   125.txt
|   |                   126.png
|   |                   126.txt
|   |                   127.png
|   |                   127.txt
|   |                   128.png
|   |                   128.txt
|   |                   129.png
|   |                   129.txt
|   |                   130.png
|   |                   130.txt
|   |                   131.png
|   |                   131.txt
|   |                   132.png
|   |                   132.txt
|   |                   133.png
|   |                   133.txt
|   |                   134.png
|   |                   134.txt
|   |                   135.png
|   |                   135.txt
|   |                   136.png
|   |                   136.txt
|   |                   137.png
|   |                   137.txt
|   |                   138.png
|   |                   138.txt
|   |                   139.png
|   |                   139.txt
|   |                   140.png
|   |                   140.txt
|   |                   141.png
|   |                   141.txt
|   |                   142.png
|   |                   142.txt
|   |                   143.png
|   |                   143.txt
|   |                   144.png
|   |                   144.txt
|   |                   145.png
|   |                   145.txt
|   |                   146.png
|   |                   146.txt
|   |                   147.png
|   |                   147.txt
|   |                   148.png
|   |                   148.txt
|   |                   149.png
|   |                   149.txt
|   |                   150.png
|   |                   150.txt
|   |                   151.png
|   |                   151.txt
|   |                   152.png
|   |                   152.txt
|   |                   153.png
|   |                   153.txt
|   |                   154.png
|   |                   154.txt
|   |                   155.png
|   |                   155.txt
|   |                   156.png
|   |                   156.txt
|   |                   157.png
|   |                   157.txt
|   |                   158.png
|   |                   158.txt
|   |                   159.png
|   |                   159.txt
|   |                   160.png
|   |                   160.txt
|   |                   161.png
|   |                   161.txt
|   |                   162.png
|   |                   162.txt
|   |                   163.png
|   |                   163.txt
|   |                   164.png
|   |                   164.txt
|   |                   165.png
|   |                   165.txt
|   |                   166.png
|   |                   166.txt
|   |                   167.png
|   |                   167.txt
|   |                   168.png
|   |                   168.txt
|   |                   169.png
|   |                   169.txt
|   |                   170.png
|   |                   170.txt
|   |                   171.png
|   |                   171.txt
|   |                   172.png
|   |                   172.txt
|   |                   173.png
|   |                   173.txt
|   |                   174.png
|   |                   174.txt
|   |                   175.png
|   |                   175.txt
|   |                   176.png
|   |                   176.txt
|   |                   177.png
|   |                   177.txt
|   |                   178.png
|   |                   178.txt
|   |                   179.png
|   |                   179.txt
|   |                   180.png
|   |                   180.txt
|   |                   181.png
|   |                   181.txt
|   |                   182.png
|   |                   182.txt
|   |                   183.png
|   |                   183.txt
|   |                   184.png
|   |                   184.txt
|   |                   185.png
|   |                   185.txt
|   |                   186.png
|   |                   186.txt
|   |                   187.png
|   |                   187.txt
|   |                   188.png
|   |                   188.txt
|   |                   189.png
|   |                   189.txt
|   |                   190.png
|   |                   190.txt
|   |                   191.png
|   |                   191.txt
|   |                   192.png
|   |                   192.txt
|   |                   193.png
|   |                   193.txt
|   |                   194.png
|   |                   194.txt
|   |                   195.png
|   |                   195.txt
|   |                   196.png
|   |                   196.txt
|   |                   197.png
|   |                   197.txt
|   |                   198.png
|   |                   198.txt
|   |                   199.png
|   |                   199.txt
|   |                   200.png
|   |                   200.txt
|   |                   201.png
|   |                   201.txt
|   |                   202.png
|   |                   202.txt
|   |                   203.png
|   |                   203.txt
|   |                   204.png
|   |                   204.txt
|   |                   205.png
|   |                   205.txt
|   |                   206.png
|   |                   206.txt
|   |                   207.png
|   |                   207.txt
|   |                   208.png
|   |                   208.txt
|   |                   209.png
|   |                   209.txt
|   |                   210.png
|   |                   210.txt
|   |                   211.png
|   |                   211.txt
|   |                   212.png
|   |                   212.txt
|   |                   213.png
|   |                   213.txt
|   |                   214.png
|   |                   214.txt
|   |                   215.png
|   |                   215.txt
|   |                   216.png
|   |                   216.txt
|   |                   217.png
|   |                   217.txt
|   |                   218.png
|   |                   218.txt
|   |                   219.png
|   |                   219.txt
|   |                   220.png
|   |                   220.txt
|   |                   221.png
|   |                   221.txt
|   |                   222.png
|   |                   222.txt
|   |                   223.png
|   |                   223.txt
|   |                   224.png
|   |                   224.txt
|   |                   225.png
|   |                   225.txt
|   |                   226.png
|   |                   226.txt
|   |                   227.png
|   |                   227.txt
|   |                   228.png
|   |                   228.txt
|   |                   229.png
|   |                   229.txt
|   |                   230.png
|   |                   230.txt
|   |                   231.png
|   |                   231.txt
|   |                   232.png
|   |                   232.txt
|   |                   233.png
|   |                   233.txt
|   |                   234.png
|   |                   234.txt
|   |                   235.png
|   |                   235.txt
|   |                   236.png
|   |                   236.txt
|   |                   237.png
|   |                   237.txt
|   |                   238.png
|   |                   238.txt
|   |                   239.png
|   |                   239.txt
|   |                   summary.json
|   |                   
|   \---__MACOSX
|       |   ._MVTec-AD
|       |   
|       \---MVTec-AD
|               ._.DS_Store
|               ._meta.json
|               
+---notebooks
|       CAC.ipynb
|       CIM.ipynb
|       Detection_Heads.ipynb
|       Detection_Heads_Bottle_Benchmark.ipynb
|       feature_extraction.ipynb
|       LFR.ipynb
|       main.ipynb
|       
+---reports
|   |   anomaly_ground_truth_samples.png
|   |   detection_heads_accuracy.png
|   |   detection_heads_f1.png
|   |   detection_heads_precision.png
|   |   detection_heads_recall.png
|   |   detection_heads_roc-auc.png
|   |   environment-check.txt
|   |   installed-packages.txt
|   |   random_anomaly_sample.png
|   |   random_test_samples.png
|   |   README-preparation-report.txt
|   |   
|   +---figures
|   |       anchor_distribution.png
|   |       dataset_distribution.png
|   |       training_loss_all_heads.png
|   |       training_loss_bottle.png
|   |       training_loss_cable.png
|   |       training_loss_capsule.png
|   |       training_loss_carpet.png
|   |       training_loss_grid.png
|   |       training_loss_hazelnut.png
|   |       training_loss_leather.png
|   |       training_loss_metal_nut.png
|   |       training_loss_pill.png
|   |       training_loss_screw.png
|   |       training_loss_tile.png
|   |       training_loss_toothbrush.png
|   |       training_loss_transistor.png
|   |       training_loss_wood.png
|   |       training_loss_zipper.png
|   |       
|   +---inference
|   |       20261229_213254_WIN_20260422_01_39_02_Pro.png
|   |       20261229_213346_007.png
|   |       20261229_213357_017.png
|   |       20261229_213425_001.png
|   |       
|   +---samples
|   \---tables
|           anchor_inventory.csv
|           dataset_distribution.csv
|           feature_inventory.csv
|           training_summary.csv
|           
+---src
|   |   dataset.py
|   |   extract_features.py
|   |   model.py
|   |   preprocessing.py
|   |   utils.py
|   |   
|   \---__pycache__
|           dataset.cpython-311.pyc
|           extract_features.cpython-311.pyc
|           model.cpython-311.pyc
|           preprocessing.cpython-311.pyc
|           
\---weights
    +---heads
    \---resnet
            wide_resnet50_2.pth
            

===== README OUTLINE =====
1. Project Overview
2. Paper Reference
3. Methodology
4. Architecture
5. Dataset
6. Implementation Pipeline
7. Installation & Requirements
8. Usage
9. Experimental Results
10. Project Structure
11. Limitations & Future Work
12. References

===== KNOWN EXPERIMENTAL CONFIGURATION =====
Dataset: MVTec-AD
Categories: 15
Feature Extractor: WideResNet50_2
Local Feature Channels: 1536
Local Feature Map: 28x28
Detection Heads: Category-specific
Output: Anomaly Map
Evaluation: Image-level Metrics
Metrics: Accuracy, Precision, Recall, F1, ROC-AUC
