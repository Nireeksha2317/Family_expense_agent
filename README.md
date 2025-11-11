# Family Expense Agent

A web based AgenticAI app that can enable family to keep a track of expenses and encourage financial discipline. Family members can converse naturally with AI Agent and enquire about total monthly expense, Annual expense till date, Spend Analysis, Spending patterns etc..They can also ask AI Agent to add/update expenses and also generate a weekly or monthly report.

Follow the steps below to set up and run the backend application.

## Steps to start backend

1. **Navigate to the backend directory**
   
    ```bash
   cd /workspace/family_expense_agent/backend
   ```
2. **Install the required dependencies**  
   
   Install all necessary Python packages using:  
   ```bash
   pip install -r requirements.txt
   ```
3. **Create Google AI Studio Key**
   
   Visit https://aistudio.google.com/ using your personal gmail id and create an API Key. If you are a first time user you might have to create a new project in https://console.cloud.google.com/ first , import it here and then create API Key.

4. **Update env with Google AI Studio Key**
   
   Once the key is created copy the key value and update the below variable in .env file

   ```GOOGLE_API_KEY=<Use your key>```

5. **Run the backend server**  
   
   Once the dependencies are installed and env is updated, start the application with:  
   ```bash
   python main.py
   ```

## Steps to start frontend

1. Find the `index.html` file inside the **frontend** directory.
2. **Configure the backend connection**  
   - Ensure that the **backend server** is up and running.  
   - Open the `apiService.js` file (usually located inside the `js` or `services` folder).  
   - Get the **host URL** or **API base URL** from the **Endpoints (Plug Icon)** in the leftside panel and look for 8080 Port.
   - Update the **host URL** or **API base URL** to match your backend’s running address.  
     Example:  
     ```js
     const API_CONFIG = {
      baseURL: "<BACKEND_URL>", // Configure the relevant backend url
      headers: {
       "Content-Type": "application/json",
      },
      };
     ```
3. **Start the frontend app**  
   - Right-click on `index.html`.  
   - Choose **"Open with Live Server"** (available in VS Code or similar editors).  
   - The application will automatically open in your default web browser.


