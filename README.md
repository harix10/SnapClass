# SnapClass

**Smart Attendance. Smarter Classrooms.**

SnapClass is a smart attendance management application built with Python
and Streamlit. It helps teachers manage subjects, enrolled students, and
attendance records, with AI-assisted attendance marking through face and
voice recognition.

> **Project status:** Working development version. Deployment and
> real-world testing are still in progress.

## Features

### Teacher

-   Teacher login and dashboard.
-   Create and manage subjects.
-   Share subject codes with students.
-   View enrolled students and attendance records.
-   Mark attendance using:
    -   **Face recognition**
    -   **Voice recognition**
-   Review detected attendance before confirming and saving it.

### Student

-   Student login and dashboard.
-   Join subjects using a shared subject code.
-   Register the information required for supported recognition-based
    attendance.
-   View relevant subject and attendance information.

### Recognition pipelines

-   Face pipeline: compares a captured face with registered student face
    data.
-   Voice pipeline: processes recorded audio, creates voice embeddings,
    and compares them with registered student voice data.

Recognition results should be reviewed before being saved. Accuracy can
vary with lighting, camera quality, microphone quality, background
noise, recording length, and the quality of the registered samples.

## Tech Stack

The project currently uses:

-   **Python** for application logic.
-   **Streamlit** for the user interface.
-   **Supabase** for database access and storage of application records.
-   **Face recognition and voice recognition pipelines** for assisted
    attendance.
-   **Pandas** for handling attendance results.
-   **Librosa** and **Resemblyzer** in the voice-processing pipeline.

See `requirements.txt` for the project's dependency list.

## Getting Started

### 1. Clone the repository

``` bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd SnapClass
```

Replace the repository URL with the URL of your GitHub repository.

### 2. Create and activate a virtual environment

**Windows (PowerShell):**

``` powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, use Command Prompt instead:

``` cmd
venv\Scripts\activate.bat
```

### 3. Install dependencies

``` bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Some recognition libraries may require additional system packages or
setup depending on the operating system and Python version.

### 4. Configure Supabase secrets

Create a Supabase project and configure the required database tables and
permissions.

In the project root, create this file:

``` text
.streamlit/secrets.toml
```

Add your project credentials:

``` toml
SUPABASE_URL = "YOUR_SUPABASE_PROJECT_URL"
SUPABASE_KEY = "YOUR_SUPABASE_SECRET_KEY"
```

Use the key expected by your application's Supabase configuration. Keep
credentials private.

**Never commit `secrets.toml`, API keys, passwords, or other credentials
to GitHub.** Add the secrets file to `.gitignore`. For deployment,
configure the same values through the hosting platform's secrets
settings rather than uploading your local secrets file.

### 5. Run the application

From the project root, run:

``` bash
streamlit run app.py
```

Streamlit will display a local URL in the terminal. Open that URL in
your browser.

## Database

SnapClass uses Supabase. The application has used the following tables:

  Table                Purpose
  -------------------- -------------------------------------------------
  `teachers`           Teacher records
  `students`           Student records and registered recognition data
  `subjects`           Subject information
  `subject_students`   Student enrolment in subjects
  `attendance_logs`    Attendance records

Make sure the table names and relationships in Supabase match the names
used in the application code. In particular, use the same spelling for
`attendance_logs` everywhere.

The exact columns, constraints, foreign keys, and Row Level Security
policies must match the SQL schema used by your version of the project.

## Deployment

SnapClass is intended to be deployable on Streamlit Community Cloud.

General deployment steps:

1.  Push the project to a GitHub repository.
2.  Open [Streamlit Community Cloud](https://share.streamlit.io/).
3.  Create a new app and select the repository, branch, and `app.py`
    entry point.
4.  Add `SUPABASE_URL` and `SUPABASE_KEY` under the app's **Secrets**
    settings using TOML format.
5.  Deploy and test the application.

Check that all required packages are listed in `requirements.txt`.
Recognition libraries can have platform-specific dependencies, so verify
that the complete app starts successfully in the cloud environment.

## Important Security and Privacy Notes

SnapClass processes biometric information, including face and voice
data. Treat this information as sensitive.

-   Obtain informed permission before collecting or processing a
    person's face or voice data.
-   Explain what data is collected, why it is collected, and how it is
    stored and deleted.
-   Restrict access to student records and recognition data.
-   Never expose Supabase secret/service-role credentials in frontend
    code or a public repository.
-   Do not rely on recognition results alone for consequential
    attendance decisions. Provide a way to review and correct mistakes.
-   Use test data while developing and testing the application.

Before using SnapClass in a real classroom, review the database access
policies, authentication flow, data retention, and applicable privacy
requirements.

## Troubleshooting

### Supabase permission errors

Check that the configured key has the required database permissions and
that the relevant schema grants and Row Level Security policies are
configured correctly.

### Relationship or schema-cache errors

Check table names, foreign-key relationships, and spelling in both
Supabase and the Python code. If the database schema has changed,
refresh the Supabase/PostgREST schema cache if needed.

### Voice recognition does not identify a student

Try recording clear speech at a normal volume, keep the microphone close
enough, reduce background noise, and ensure the student has a valid
registered voice profile. Recognition scores depend on recording
quality.

### Deployment dependency errors

Check the deployment logs and confirm that `requirements.txt` includes
the required packages and compatible versions. Some machine-learning and
audio packages may need additional system dependencies.

## Contributing

Suggestions, bug reports, and improvements are welcome. For substantial
changes, consider opening an issue before submitting a pull request.

## License

No license has been specified yet. Unless a license is added to this
repository, the default copyright rules apply and reuse is not
automatically permitted.
