# Content model of QDT County

This document gives the content types of the QDT County sites, and the fields of each type. The Hugo site reads the files in `content/` and `data/` directly. The WordPress site loads the same files with an import script. Decap CMS uses the same fields.

> All the people, meetings, documents and numbers are invented. QDT County is a fictional county.

## Folders

| Folder | Content type | Files |
| --- | --- | --- |
| `content/alerts/` | Alert | One Markdown file for each alert |
| `content/departments/` | Department | One folder for each department, with `index.md` |
| `content/meetings/` | Meeting | One folder for each meeting, with `index.md` and the PDF files of the meeting |
| `content/documents/` | Document | One folder for each document, with `index.md` and the PDF file |
| `content/events/` | Event | One Markdown file for each event |
| `content/news/` | News item or public notice | One Markdown file for each item |
| `content/jobs/` | Job | One Markdown file for each job |
| `content/staff/` | Staff contact | One Markdown file for each person. These files make no page of their own. |
| Other folders in `content/` | Page | Sections and pages of the site |
| `data/` | Site settings | The county address, the top tasks and the menu |
| `site-data/home.json` | Home page | The hero text, the cards and the boxes of the home page. Only the Hugo version has this file. |

## Dates

- `publishDate` is the date when the item becomes visible on the site.
- `expiryDate` is the date when the item leaves the site. Alerts, jobs and public notices have one.
- `date` is the date of the item itself: the date of a meeting, the start of an event, or the date of a document.
- Hugo does not show an item before its `publishDate` or after its `expiryDate`. A build each night, and a build at each change, keep the site current.

## Fields of each type

### Alert

| Field | Content |
| --- | --- |
| `title` | The text of the alert, in one or two sentences |
| `level` | `info`, `warning` or `emergency` |
| `link` | The page with more information (optional) |
| `publishDate`, `expiryDate` | The start time and the end time of the alert |

### Department

| Field | Content |
| --- | --- |
| `title` | The name of the department |
| `office_type` | `department` or `constitutional officer` |
| `summary` | One sentence about the department |
| `icon` | The name of an icon in `brand/icons/` |
| `services` | A list of the main services |
| `phone`, `email`, `address`, `hours` | The contact data |
| `head` | The file name of the staff contact who leads the department |

### Meeting

| Field | Content |
| --- | --- |
| `title` | The public body and the type of meeting |
| `body` | `Board of Supervisors` or `Planning Commission` |
| `date` | The date and time of the meeting |
| `location` | The room and the building |
| `notice_posted` | The date when the County posted the notice |
| `agenda`, `packet`, `minutes` | The PDF files in the folder of the meeting (empty if not available) |
| `agenda_posted` | The date when the County posted the agenda |
| `minutes_approved` | The date of the meeting that approved the minutes |
| `minutes_posted` | The date when the County posted the approved minutes |
| `video` | The address of the video (empty in this demonstration) |

The sites calculate two dates from the Virginia Freedom of Information Act:

- The last day for the notice: three working days before the meeting (Code of Virginia § 2.2-3707).
- The last day for the minutes on the website: seven working days after their approval (Code of Virginia § 2.2-3707.2).

### Document

| Field | Content |
| --- | --- |
| `title` | The title of the document |
| `doc_type` | For example `Budget`, `Form`, `Guide`, `Map`, `Ordinance`, `Plan`, `Policy` or `Report` |
| `department` | The file name of the department |
| `date` | The date of the document |
| `file` | The PDF file in the folder of the document |
| `pages` | The number of pages of the PDF file |
| `summary` | One sentence about the document |

### Event

| Field | Content |
| --- | --- |
| `title` | The name of the event |
| `date`, `end` | The start and the end |
| `location` | The place |
| `department` | The department that organizes the event |
| `cost` | The cost, or `Free` |
| `summary` | One sentence about the event |

### News item or public notice

| Field | Content |
| --- | --- |
| `title` | The headline |
| `news_type` | `news`, `notice` or `press release` |
| `date` | The date of the item |
| `department` | The department that wrote the item |
| `summary` | One sentence for the lists |
| `expiryDate` | For a public notice: the day after the hearing or the end date |

### Job

| Field | Content |
| --- | --- |
| `title` | The job title |
| `department` | The file name of the department |
| `job_type` | `Full time` or `Part time` |
| `pay` | The pay range |
| `closes` | The last day to apply (also `expiryDate`) |
| `summary` | One sentence about the job |

### Staff contact

| Field | Content |
| --- | --- |
| `title` | The name of the person |
| `role` | The job title or the office |
| `department` | The file name of the department |
| `district` | For a member of the Board of Supervisors: the district |
| `phone`, `email` | The contact data |

### Home page

The file `site-data/home.json` has the settings of the home page. Editors change it on the **Home page** screen of the editor. The next meetings, the events and the news come from their folders, not from this file.

| Field | Content |
| --- | --- |
| `hero` | The small heading, the title, the text and the image at the top of the page |
| `popular` | The links below the search box: a label and a link for each |
| `cards` | The cards of the top tasks: a label, one short line of text, a link and an icon |
| `regular_meetings` | The public bodies and the days and times of their regular meetings |
| `feature` | The blue box: a title, a text, a button and an optional last date |
| `alert_box` | The yellow box about the emergency alerts |
| `bulletin` | The cards of the community bulletin: a small heading, a title, a text and a link |
| `explore` | The three cards with an image: a menu group, an image, a text and the text of the last link |
| `about` | The green band about the County: a title, a text and four numbers |
