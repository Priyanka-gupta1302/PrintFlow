# Research – PrintFlow

## Problem in Five Lines

1. During my visit to Pankaj Gupta's printing shop at [actual shop location] on [actual date], I observed that managing different printing orders can become challenging.
2. Each customer has different requirements, including page count, number of copies, colour printing and binding.
3. These differences make it difficult for the shopkeeper to estimate the completion time of every order accurately.
4. During busy periods, multiple pending orders can make it harder to manage customer waiting times and communicate expected delivery times.
5. Therefore, I identified a need for a simple tool that uses previous printing-job records to estimate completion time and help the shopkeeper manage the workload.

## Existing solutions

### Solution 1: PrintPace
Source: https://www.printpace.com/features/job_tickets

# Actual features:

PrintPace is a print management system designed to manage printing operations. Its features include:
- Job tickets and tracking: Tracks printing jobs, their current status and compares them with previous jobs.
- Print estimation: Calculates job estimates based on pricing policies, material costs and production methods.
- Scheduling: Helps organise jobs across different machines and monitor production schedules.
- Delay management: Helps identify delayed jobs, blocked work and production issues.
- Reporting: Provides dashboards and reports to understand business performance.

# Why it may not fit this specific shop:

PrintPace offers several features for managing a complete printing business, including scheduling, inventory, invoicing and reporting. However, based on my understanding of Pankaj Gupta's shop, my identified problem is much narrower: estimating the completion time of individual printing jobs. Building and maintaining a complete management system may be more than what is required for this particular problem. I therefore decided to explore a smaller tool focused only on estimating job completion time using actual printing records.

### Solution 2: Prinko
Source: https://www.prinko.in/xerox-shop-software

# Actual features:

Prinko is software designed for Indian Xerox and photocopy shops. Its main features include:
- QR code uploads: Customers can scan a shop QR code and upload documents from their phones.
- Print instructions: Customers can select black-and-white or colour printing, copies, page ranges, paper size and orientation.
- Order queue: Organises incoming printing orders in a structured queue.
- Printer connection: Connects the shop dashboard with configured printers through a Windows computer.
- Payment options: Supports cash payments and configured online payment options.
- Order history: Allows the shop to view recent orders and manage printing settings.

# Why it may not fit this specific shop:

Prinko mainly focuses on receiving customer documents, organising print instructions and managing the printer-side workflow. However, the problem I identified during my conversation with Pankaj Gupta is estimating how long different printing jobs will take, especially when multiple orders are pending. Its main features do not specifically address the historical job-time estimation that I wanted to explore. Therefore, I chose to build PrintFlow as a small, focused tool using the shop's actual printing records.

## What I Learned from the Research

After researching PrintPace and Prinko, I understood that existing printing software mainly focuses on managing complete printing-shop operations, such as customer orders, job tracking, printer management and billing. These solutions offer several useful features, but my project focuses on one specific problem: estimating the completion time of different printing jobs.

From my conversation with Pankaj Gupta, I realised that a small local printing shop may not need a complicated software system to address this particular difficulty. A simple tool like PrintFlow is worth testing because it uses actual printing-job records to calculate estimated completion times. It is designed around the shop's daily requirements and can be tested without changing the existing way of working. I want to find out whether this small solution can help the shopkeeper provide customers with more realistic waiting-time estimates.
