        ## <span style="color:#2F7DDE">Tuning an XGBoost Model</span>

        ### <span style="color:#2F7DDE">Mental Map</span>

        Groww-style pod tunes XGBoost on Seller A parcels; training AUC can rise while validation stalls.

        ---

        ### <span style="color:#2F7DDE">What You'll Learn</span>

        - Early stopping on a validation `eval_set`.
        - Row/column subsample and `reg_lambda`.
        - Categorical dtype support in Colab XGBoost.
        - Read diverging train/validation curves; contrast LightGBM leaf-wise growth.

        ### <span style="color:#2F7DDE">One Question to Carry Into the Session</span>

        Stop boosting when validation or train stops improving?