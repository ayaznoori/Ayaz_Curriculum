        ## <span style="color:#2F7DDE">Cross-Validation and Tuning with Pipelines and Rare Classes</span>

        ### <span style="color:#2F7DDE">Mental Map</span>

        ```mermaid
        %%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
        flowchart TB
          CUR["<b>Current Session</b><br/>Cross-Validation, Tuning, Pipelines and Rare Classes"]
          Q["<b>The Big Question</b><br/><i>Why does one offline test score lie when late parcels are rare?</i>"]
          CV["<b>Course use case</b><br/>Run stratified five-fold CV and a pipeline grid on **120** SHOP-A parcel rows"]
          RL["<b>Real-world example</b><br/>A data lead reports mean CV F1 instead of one lucky split before shipping alerts"]

          CUR ==> Q
          Q ==>|&nbsp;Used in the course&nbsp;| CV
          Q ==>|&nbsp;Seen in real life&nbsp;| RL

          classDef currSes fill:#ef6c00,stroke:#e65100,color:#ffffff,stroke-width:3px
          classDef ask fill:#1565c0,stroke:#0d47a1,color:#ffffff,stroke-width:3px
          classDef val fill:#2e7d32,stroke:#1b5e20,color:#ffffff,stroke-width:3px
          class CUR currSes
          class Q ask
          class CV,RL val
          linkStyle default stroke-width:3px
        ```

        ---

        ### <span style="color:#2F7DDE">What You'll Learn</span>

        Why does one offline test score lie when late parcels are rare?

        By the end of this session, you will be able to:

        - <span style="color:#D9660B">**Average**</span> five fold F1 scores on Seller A parcel features
- <span style="color:#D9660B">**Check**</span> late rate on every validation fold
- <span style="color:#D9660B">**Tune**</span> inverse regularisation C with `GridSearchCV`
- <span style="color:#D9660B">**Chain**</span> scaling and logistic regression in one `Pipeline`
- <span style="color:#D9660B">**Balance**</span> recall on sixteen rare late parcels with class weights

        > <span style="color:#2F7DDE">**Topics you will meet:**</span> k-fold cross-validation; stratified splitting; grid search tuning; scikit-learn Pipeline; class weights
        >
        > Join the session to learn each of these in detail.

        ---

        ### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

        When only one in eight parcels is late, a single train-test split can read F1 **0.0** even when the model still helps. Cross-validation, stratified folds, pipelines, and class weights are how Flipkart-style desks report honest scores before turning alerts on or off.

        ---

        ### <span style="color:#2F7DDE">Parcel Alert Puzzle</span>

        Seller A ships from shop code **SHOP-A**. The desk works on invented parcel rows for teaching only.

        > <span style="color:#D9660B">**Wonder about this:**</span> What would you check before trusting one offline score?

