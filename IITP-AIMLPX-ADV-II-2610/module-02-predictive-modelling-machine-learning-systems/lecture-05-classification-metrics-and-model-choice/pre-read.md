        ## <span style="color:#2F7DDE">Classification Metrics and Model Choice</span>

        ### <span style="color:#2F7DDE">Mental Map</span>

        A Flipkart-style fulfillment desk reviews Seller A (SHOP-A) parcel alerts on 120 rows—16 labelled late.

        ```mermaid
        flowchart TB
          CUR["<b>Current Session</b><br/>Classification Metrics and Model Choice"]
          Q["<b>The Big Question</b><br/><i>Why can 87% accuracy hide every miss?</i>"]
          CV["<b>Course use case</b><br/>Confusion matrix, precision, recall, F1, baseline, one metric bake-off"]
          RL["<b>Real-world example</b><br/>Fraud alerts where rare events matter more than overall accuracy"]

          CUR ==> Q
          Q ==>|&nbsp;Used in the course&nbsp;| CV
          Q ==>|&nbsp;Seen in real life&nbsp;| RL
        ```

        ---

        ### <span style="color:#2F7DDE">What You'll Learn</span>

        By the end of this session, you will be able to:

        - <span style="color:#D9660B">**construct**</span> a confusion matrix on a held-out test fold.
        - <span style="color:#D9660B">**compute**</span> precision, recall, and F1 for the late class.
        - <span style="color:#D9660B">**explain**</span> why a majority-class guess can score high accuracy.
        - <span style="color:#D9660B">**compare**</span> two models on one agreed metric.

        > <span style="color:#2F7DDE">**Topics you will meet:**</span> Confusion matrix; Cost of each error; Precision, recall and F1; Decision threshold; Accuracy on imbalanced data; Baseline model to beat; Comparing models on one metric.

        ---

        ### <span style="color:#2F7DDE">One Question to Carry Into the Session</span>

        When late parcels are costly, which metric punishes false negatives—accuracy or recall on late?