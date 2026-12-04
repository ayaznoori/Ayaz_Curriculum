        ## <span style="color:#2F7DDE">Clustering for Customer Segments</span>

        ### <span style="color:#2F7DDE">Mental Map</span>

        ```mermaid
        %%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
        flowchart TB
          CUR["<b>Current Session</b><br/>Clustering for Customer Segments"]
          Q["<b>The Big Question</b><br/><i>Why scale before k-means?</i>"]
          CV["<b>Course use case</b><br/>Cluster SHOP-A buyers in Colab"]
          RL["<b>Real-world example</b><br/>Grouping hostel mates by study hours and mess visits"]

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

        Have you ever grouped friends by habits not names?

        By the end of this session, you will be able to:

        - <span style="color:#D9660B">**practice**</span> one skill from the topic list.
- <span style="color:#D9660B">**read**</span> outputs before trusting a score.
- <span style="color:#D9660B">**explain**</span> the idea in plain words.
- <span style="color:#D9660B">**apply**</span> the step on Seller A rows.

        > <span style="color:#2F7DDE">**Topics you will meet:**</span> K-means idea; Fitting k-means; Silhouette score; Agglomerative clustering; DBSCAN idea; Fitting DBSCAN.
        >
        > Join the session to learn each of these in detail.

        ---

        ### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

        Unscaled columns dominated centroids.

        A <span style="color:#D9660B">**centroid**</span> is a cluster centre point.

        ---

        ### <span style="color:#2F7DDE">Segment Puzzle</span>

        | k | 3 |
        |:--|:--|


        ---

        ### <span style="color:#2F7DDE">One Question to Carry Into the Session</span>

        What label does DBSCAN give noise?
