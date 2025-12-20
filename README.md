Vercel: https://linknotes-two.vercel.app

Public Repo Link: https://github.com/shreyas1355/388JFinalProject


Final Write-Up:

Project Title: 

LinkNotes


Team Members:

Shreyas Bachu


Overview:

LinkNotes is a small flask web app that allows users to save URLs as bookmarks along with a short markdown annotation, attach one or more tags, add comments on links. The app extracts simple metadata (page title and description) from the save url to produce a nicer display. Users can search and filter their links by either a keyword or tag search. Users can also have private and public links. Private links can be seen only once logged in while public links can be viewed by users not logged in.


Describe what functionality will only be available to logged-in users:

Only authenticated users can create new links with annotation and tags, edit or delete their own links, add comments to any public link, mark their links private or public, mark/unmark their link as favorite.

Forms:

Registration form for when users make their own account 
Login form for logging in users. 
Create / Save Link form 
Comment on Link Form


Routes/Blueprints:

The application is organized using two blueprints: auth and links. The auth blueprint handles user authentication and includes routes for user registration, login, and logout, allowing users to manage their own authentication. The links blueprint manages the core functionality of the site, including viewing public links, creating new links, deleting owned links, and adding comments to public links.


Describe what will be stored/retrieved from MongoDB:

MongoDB is used to store user accounts, saved links, and comments. The users collection stores login credentials and basic profile information, while the links collection stores each link’s URL, title, tags, annotations, visibility (public or private), owner ID, and associated comments. The application retrieves this data to display public links to all users, private links to authenticated users, and to manage link creation, deletion, searching, and commenting.


Describe what Python package or API you will use and how it will affect the user experience:

The application uses the Requests and BeautifulSoup4 Python packages to automatically generate link previews when a user saves a URL. When a link is added, the app fetches the webpage and extracts metadata such as the page title and description, which are then displayed alongside the link. This improves the user experience by making saved links easier to recognize and browse without requiring users to manually enter descriptive information.
















