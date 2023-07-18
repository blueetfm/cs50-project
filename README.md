# YOUR PROJECT TITLE
#### Video Demo:  https://youtu.be/7O04mzRnDoI
#### Description:

# Your README.md file should be minimally multiple paragraphs in length, and should explain what your project is, what each of the files you wrote for the project contains and does, and if you debated certain design choices, explaining why you made them. Ensure you allocate sufficient time and energy to writing a README.md that documents your project thoroughly. Be proud of it! If it is too short, the system will reject it.

My project, Thrift-Spend, is essentially a budget tracker / general finance app that allows you to track your day-to-day expenses to aid better financial planning.

Going through the html templates:
1. Register.html allows the user to register for an account, and in doing so, to stipulate a budget for themselves, and that the tracker will adhere to.
2. Login.html allows the user to log in. It borrows the 'session' file systems that were used in finance.
3. Index.html is the homepage of the website. Once you're logged in, you'll be able to see 2 Google charts. The first one is a donut chart that tracks the user's monthly expenses by category. Below that is a line chart that tracks the user's daily expenses within that month. Both charts will display the user's available budget balance as of the day.
Though it's a little hard to see, there's also a dropdown menu to toggle through different months if the user wishes to look back on past expenses.
4. Track.html is the page/path through which users log their expenses under different categories.
5. Update.html allows the user to update their budget
6. Lastly, convert.html is the currency converter page that utilizes an API to allow users to convert amounts across a large variety of currencies.


Files:
1. helpers.py includes the information needed for the currency converter API, and also a function that checks for floats.
2. project.db is an SQL file that tracks users' accounts and their transactions.


There were certain dilemmas I faced in the implementation, namely, how I wished to display the charts, and additional details I wanted to add to the budget tracker.
First, as I drew inspiration from a financial tracker app that I use daily, I longed for the charts I displayed to be as aesthetically pleasing and user-friendly as the ones I use in real life, but I was highly restricted by my ability and knowledge (or lack thereof), and thus I decided to default to a Google Chart for now. However, in the future, when I am able to dedicate more time and effort to projects in the future, I would love to be more in control of the design of such charts.
Secondly, I wanted to add more technologically-savvy features, such as the ability to link to credit cards / bank accounts so transactions could automatically be logged, but, as above, I believe I will only be able to do so in the future with more experience.