## Week 1

For the first week, I was just exploring different ideas for my project. Because most of my previous experience has been with supply chain and some economics data, I wanted to work with something completely different.

I have always been into cars, and I enjoy watching Formula 1 races, so I started looking at F1 data projects. The Safety Car topic caught my attention because a race can change a lot after just one Safety Car. I thought it would be cool to find out if the data actually shows which drivers and teams benefit from these situations.

So for now, I decided to go with the F1 Safety Car Impact Analysis project and see where I can take it.


## Week 2

This week I focused on finding the data and setting up my GitHub repository. I looked at the F1 data sources I could use and started thinking about what information I actually need, such as race results, lap data, pit stops, and Safety Car events.

I also created my GitHub repository and posted my project proposal and timeline.


## Week 3
I was not able to make much progress on the capstone this week because I was busy applying for jobs and working on career opportunities.


## Week 4
This week I mostly played with data. Did some EDA to understand what data I am working with. Things are picking up now as we are getting close to halfway of our semester. The fun part right now is to figure out how I can host in steamlit. Never used it before, so will be fun. I also updated my data source section as well. 


## Week 5
This week I started working with FastF1 to pull race data. I wrote a small test script to get the track status and find when the Safety Car came out in a race. It worked for the test race, which was a good feeling. Next step is to find the positions of drivers before and after the Safety Car.


## Week 6
Not much capstone work this week. Job applications and an interview took over most of my time. Honestly it felt a bit like a pit stop, you lose some time now but you come out with fresh tyres. I did read through some FastF1 docs, so at least the engine was still running.


## Week 7
This week was frustrating. FastF1 suddenly stopped working because the F1 live timing archive got locked, and every request was giving me an error. I spent some time trying to fix it before figuring out it was not my code. After looking around I found OpenF1, which is a free API with data from 2023 onwards. So I decided to switch my data source and limit the project to 2023 to 2026.


## Week 8
Not a good week for the capstone. I had more interviews and follow ups with companies, so I could not really work on the project. Also Barca lost to Real Madrid and PSG, so the week was not going well in general. But Barca always comes back, so I am not worried. Next week I will get back to it.


## Week 9
This week I finally got back to work. I rewrote my code to use OpenF1 and started finding the Safety Car periods from the race control messages. It was harder than I expected because there were a lot of cases to handle, like Virtual Safety Cars, red flags, and races ending under the Safety Car. Took some time but got it working. Feels good to be back on track.


## Week 10
This week I ran the code for all 90 races from 2023 to 2026. It took a while because the API only lets you make a limited number of calls, so I saved all the raw data on my laptop so I don't have to pull it again. Found 60 Safety Car events in 43 races. Also found a funny bug where "CHEQUERED FLAG" was counted as a red flag because it has "RED FLAG" inside it. Fixed that too.


## Week 11
This week I made the sqlite database. Made tables for races, safety cars, driver results and team colors, and added some views so it is easier to get the numbers for the dashboard. Started seeing some cool results. Drivers in 16th or lower gain a little more than one place per safety car, and the top 3 actually lose places.


## Week 12
Worked on the dashboard design this week. I made a few mockups first and picked the race programme one because it looked the most like F1. Then started building it in Streamlit. Never thought fonts and layout would take more time than the charts but they did.


## Week 13
Thanksgiving week so not too much work. I cleaned up my code to make it simpler and pushed the data and database to GitHub. Also showed the dashboard to my professor. He said people who don't watch F1 won't understand some words like "pitted" or "P16", so I changed everything to simple words.


## Week 14
Put the dashboard online with Streamlit Cloud, so now anyone can open it with a link. Had a dry run with my professor and got more feedback, split it into tabs and tell more of a story. Added the tabs and made my slides for the final presentation. Nice to see everything finally coming together.
