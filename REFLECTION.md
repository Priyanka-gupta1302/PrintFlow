# Reflection – PrintFlow

# 1. What did I initially misunderstand about the shop's problem?

Initially, I thought the main problem was managing the number of printing orders. But after visiting the shop and talking to Pankaj Gupta, I realised that the bigger challenge was estimating how much time each order would take. Every job is different depending on the number of pages, copies, colour printing and binding requirements. I understood that managing customer expectations about waiting time was also an important part of the problem.

# 2. What did the shopkeeper say that changed my plan?

During the conversation, I understood that giving customers an accurate completion time is not always easy, especially when multiple orders are pending. This changed my initial plan. Instead of building a complicated order-management system, I decided to focus on a simple tool that estimates printing time using previous job records. I wanted the tool to be easy to understand and useful in the shop's daily work.

# 3. What feature would I remove if I had less time?

If I had less time, I would remove the detailed breakdown of different printing categories and focus only on the main time-estimation feature. My priority would be to make sure that the application correctly reads the CSV file, calculates an estimated completion time and displays the result clearly. I believe a simple working solution is more useful than adding too many features.

# 4. Where did AI help me?

AI helped me understand how to structure the Python project and organise the CSV data. It also helped me with Python syntax, Pandas operations, error handling and planning the Streamlit interface. It saved time while solving coding-related problems and helped me understand different ways to calculate estimated printing time.

# 5. Where did AI waste time or suggest something unsuitable?

Sometimes AI suggested adding complicated features that were not necessary for a small printing shop. Some suggestions made the project look more advanced but did not directly solve the shopkeeper's actual problem. I also realised that AI-generated suggestions cannot replace information collected through real observation. I had to check the suggestions and keep only the features that made sense for this project.

# 6. What should the shopkeeper never trust this tool to decide?

The shopkeeper should never completely depend on PrintFlow to promise an exact delivery time to customers. The application only provides an estimate based on previous printing records. It cannot fully understand unexpected machine problems, electricity interruptions, urgent orders or changes in workload. The shopkeeper should use personal experience and judgement before confirming the final delivery time.

# 7. What would I improve after testing it with the person?

After testing the application with Pankaj Gupta, I would ask for his feedback about whether the estimated times are practical and easy to understand. I would improve the estimation method using more real printing-job records and include additional factors if they affect completion time. I would also make the interface simpler so that the shopkeeper can enter job details quickly without needing technical knowledge.
