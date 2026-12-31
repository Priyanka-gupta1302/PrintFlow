## How the algorithm works

The application uses a simple statistical approach.

Step 1: Calculate printed units
      
       Printed Units = Pages × Copies

Step 2: Calculate processing rate for historical jobs
       
       Processing Rate = Actual Minutes ÷ Printed Units

Step 3: Find the median historical rate

       It first looks for jobs with the same colour and binding combination. If there are fewer than three matching historical records, it uses the overall historical median.

Step 4: Estimate a new job
       
        Estimated Minutes = Printed Units × Median Processing Rate

Step 5: Median Processing Rate

       Median Processing Rate = Median of Historical Processing Rates

Step 6: Total Pending Queue Time

        Total Pending Queue Time = Sum of Estimated Minutes for All Pending Jobs

Step 7: Estimated Completion Time (Clock Time)

        Estimated Finish Time = Current Time + Estimated Minutes

Step 7: Example Calculation

        Pages = 50
        Copies = 2

        Printed Units = 50 × 2
        Printed Units = 100

        Median Processing Rate = 0.08 minutes per unit

        Estimated Minutes = 100 × 0.08
        Estimated Minutes = 8 minutes

Step 8: Calculate pending workload

The application estimates the duration of currently pending jobs and adds that to the new job's estimated processing time.

This gives the shopkeeper an approximate workload estimate.