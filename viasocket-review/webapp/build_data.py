# Builds reviews.json (one app per line) for the review desk page. Edit here, then run: python3 build_data.py
import json
B=lambda s,a,i,x,f,c=0:{"s":s,"a":a,"i":i,"x":x,"f":f,"c":c}
W=[("connection",10),("fields",20),("code",20),("dropdowns",10),("triggers",15),("samples",10),("limits",10),("publish",5)]
apps=[]
apps.append({"id":"tender-radar","name":"Tender Radar","domain":"tender-radar.co.uk","reviewed":"2026-12-14","state":"Private draft, nothing published","counts":{"actions":6,"triggers":2,"connections":1},"score":56,
"areas":{"connection":40,"fields":85,"code":40,"dropdowns":85,"triggers":60,"samples":50,"limits":20,"publish":40},
"dry":{"status":"done","note":"6 actions and 2 triggers ran and passed with Limit 3. The tender dropdown loaded 26 options. The page loop was read in the code, not run, to protect the quota."},
"line":"Everything runs, but the connection shows the API key, three list actions loop over every page, and the limits are written nowhere.",
"bugs":[
B("P0","connection","Connection","The connection label shows the API key.","Use a fixed label such as Tender Radar."),
B("P0","fields","List Matches, List Renewals, Search Contracts","The documented Format option (json or csv) has no field.","Add a Format dropdown."),
B("P1","limits","Connection and all 6 actions","60 calls a minute and 5,000 a day are not stated, nor that a lapsed trial returns an error.","Add the limits to the connection help and each description."),
B("P1","code","List Matches, List Renewals, Search Contracts","With Limit empty the code reads every page in a loop.","Make one request. Keep Limit and Cursor."),
B("P1","samples","List Matches, List Renewals, Search Contracts","The Limit help says to leave it empty to read every page.","Write: Page size 1 to 200, default 50."),
B("P1","code","List Renewals","The response is rebuilt and drops total, source, since and scope.","Return the full response."),
B("P1","dropdowns","Get Tender","The tender ID is a dropdown of only your matches, but the API takes any notice.","Make it a plain text field. Help: get it from List Matches, List Renewals or Search Contracts."),
B("P1","code","Search Contracts, Get Tender, Get Buyer, Search Suppliers","Hard-coded errors such as Buyer name is required.","Remove them. The fields are already required."),
B("P1","code","All 6 actions, New Match, New Renewal","Code is not wrapped in a named async function.","Wrap it, per the team rule."),
B("P1","connection","Connection","The test call sets the Bearer header itself and has no error handling.","Remove the header and add try/catch."),
B("P1","triggers","New Match, New Renewal","A record that appears late can be missed for good.","Poll once a day after 09:00 UK, or widen the window."),
B("P1","triggers","New Match, New Renewal","Nothing says a Tender Radar profile and daily digest must be set up first.","Add the note to the description."),
B("P2","fields","List Matches, List Renewals, Search Contracts, Search Suppliers","No Response Fields choice.","Add it."),
B("P2","samples","Search Suppliers, Get Buyer, Get Tender","No sample. Search Suppliers also has no message for an empty list.","Save a real run as the sample. Add No data found."),
B("P2","fields","Search Contracts","Awarded After is plain text, the docs say date.","Use a date field."),
B("P2","triggers","New Match, New Renewal","A help field sits inside a polling trigger, results come oldest first, and the fallback window is 24 hours.","Move the help to the description, sort newest first, use 15 minutes."),
B("P2","triggers","New Renewal","Its help says new matches.","Reword to renewals."),
B("P2","connection","Connection","The help links to the API docs, not the key page.","Link the Connections page."),
B("P3","samples","List Matches, New Match, New Renewal","Samples look fake or copied.","Use a real run."),
B("P3","publish","Plug","White brand colour and a 64 px logo.","Set the brand colour and a larger logo.")],
"dropdowns":[["Band, Order, Scope, Years","ok","All documented values present"],["Region (Search Suppliers)","ok","15 of 15"],["Supplier types","ok","4 of 4, multiselect allowed because the values are fixed"],["Format (3 list actions)","bad","2 documented values, no field"],["Get Tender ID","bad","Loads 26 options, but should be plain text"]],
"versions":{"current":"API v1, the only version","rows":[["All actions and triggers","v1","Current"]]},
"missing":[["New Contract Award trigger","API only","Low"]],
"comp":"Not listed on Zapier, n8n or Pipedream. Make not checked for this app."})

apps.append({"id":"todoist","name":"Todoist","domain":"todoist.com","reviewed":"2026-12-14","state":"Live, public","counts":{"actions":13,"triggers":4,"connections":2},"score":39,
"areas":{"connection":35,"fields":65,"code":25,"dropdowns":35,"triggers":50,"samples":30,"limits":10,"publish":50},
"dry":{"status":"none","note":"No Todoist test account is connected, so nothing was run. Every finding comes from the code, the forms and Todoist's docs."},
"line":"Urgent priority creates a normal task, four actions still use the old API, label actions send the wrong value, and the connection can break after one hour.",
"bugs":[
B("P0","dropdowns","Create Task, Update Task","Priority is backwards: Urgent sends 1, but Todoist uses 4 for urgent.","Set Urgent 4, High 3, Medium 2, Low 1."),
B("P0","code","Find or Create Project, Invite Collaborator, Filter tasks and assign label, Assign label to task using task Id","They still call the old REST v2 and Sync v9 APIs.","Move all four to API v1."),
B("P0","code","Filter tasks and assign label","It sends the label ID where Todoist wants the label name.","Send the name."),
B("P0","dropdowns","Assign label to task using task Id, Filter tasks and assign label","The shared-label list is broken: it reads a name from plain text values.","Use the text as label and value."),
B("P0","connection","Connection","No code to renew the login. New Todoist apps get one-hour tokens. Depends on the app type, not confirmed.","Add the renew step."),
B("P0","code","Shared error handler","It hides Todoist's real error text, including plan errors.","Read Todoist's error field."),
B("P1","limits","Connection and all actions","Plan caps and limits are not stated (Free: 300 tasks, 5 projects, 5 people per project).","Add them to the help and descriptions."),
B("P1","dropdowns","Create Task, Update Task","The due-date language list has wrong values and lacks pt_BR, tr, zh_CN and zh_TW.","Use the 17 documented values."),
B("P1","fields","Create Task","Days from Today for the deadline does nothing.","Compute the date or remove the option."),
B("P1","code","Update Task","Assignee ID is sent as text, and the due date uses a date-time format.","Send a number. Use YYYY-MM-DD."),
B("P1","dropdowns","Update Task, Complete Task, Move Task, Add Comment","Task ID is a dropdown.","Make it plain text. Help: Task ID from List Tasks."),
B("P1","code","Invite Collaborator","Todoist answers 200 even when an invite fails, and the code never checks.","Read the per-command status."),
B("P1","code","Find or Create Project","The API has no upsert, so two runs can create duplicates.","Replace with List Projects and Create Project."),
B("P1","code","Filter tasks and assign label","Two jobs in one: it filters, then updates each task in a loop and swallows failures.","Split into Find Tasks and Add Label to Task."),
B("P1","code","List Tasks, List Workspace Folders","Both loop over every page, and the cursor is hidden.","One request. Show Cursor and Limit."),
B("P1","dropdowns","Create Project","View Style has 3 of the 4 documented values.","Add table."),
B("P1","triggers","Project Created, New Incomplete Task","Only page 1 is read, so new items beyond 200 are missed.","Follow the cursor or use the activity log."),
B("P1","triggers","New Task Created in Project","It walks the whole project on every run.","Stop early and reset the cursor."),
B("P1","triggers","New Complete Task","The live version has the old help and no sample. The webhook is not verified.","Publish the newer version and add the note."),
B("P2","fields","Add Comment","The notify-users field is missing.","Add it as comma-separated IDs."),
B("P2","publish","Complete Task, Move Task","Category is CREATE.","Set UPDATE."),
B("P2","connection","Connection","The test call uses the heavy Sync API.","Use the user endpoint."),
B("P2","samples","Create Task, Update Task, Complete Task, Move Task, Add Comment","Samples are invented.","Use the docs example or a real run."),
B("P2","publish","Plug","About 25 unpublished drafts are empty shells with no code.","Delete the duplicates. Build the useful ones."),
B("P3","samples","Create Project, Find or Create Project","Descriptions read like a changelog.","Write one sentence about what the action does.")],
"dropdowns":[["Priority (Create Task, Update Task)","bad","4 of 4 values, labels reversed"],["Due language","bad","17 options, 4 wrong"],["View Style (Create Project)","bad","3 of 4"],["Project colour","ok","20 of 20"],["Duration unit","ok","2 of 2"],["Labels list","bad","Breaks for shared labels"]],
"versions":{"current":"API v1. It replaces Sync v9 and REST v2. No shutdown date published.","rows":[["Create Task, Update Task, Complete Task, Move Task, Add Comment","API v1","Current"],["Create Project, List Tasks, Get Workspaces, List Workspace Folders","API v1","Current"],["Find or Create Project","REST v2","Legacy"],["Filter tasks and assign label","REST v2","Legacy"],["Assign label to task using task Id","REST v2","Legacy"],["Invite Collaborator","Sync v9 and REST v2","Mixed"],["Old connection v1","Sync v9","Legacy"]]},
"missing":[["Find Task or Search Tasks","4 of 4","High"],["Get Task","3 of 4","High"],["Delete Task","3 of 4","High"],["Reopen Task","3 of 4","High"],["List, Get, Update, Delete Project","3 of 4","High"],["Sections","3 of 4","High"],["Labels","3 of 4","High"],["Comments: list, get, update, delete","3 of 4","High"],["Find User","2 of 4","High"],["List Project Collaborators","2 of 4","High"],["Raw API Request","2 of 4","High"],["Updated Task trigger","2 of 4","High"],["Quick Add Task","1 of 4","Medium"],["Create Reminder","1 of 4","Medium"]],
"comp":"viaSocket 13 actions and 4 triggers. Zapier 14 and 3. Pipedream 45 and 8. n8n 36 operations, no trigger. Make 39 and 1."})

apps.append({"id":"airtable","name":"Airtable","domain":"airtable.com","reviewed":"2026-12-14","state":"Live, public","counts":{"actions":22,"triggers":2,"connections":15},"score":40,
"areas":{"connection":45,"fields":60,"code":35,"dropdowns":40,"triggers":35,"samples":40,"limits":10,"publish":40},
"dry":{"status":"partial","note":"List Bases passed and the Bases dropdown loaded 27 options. The other 10 checks hit Airtable's rate limit (429) because the batch was too large, so they are inconclusive."},
"line":"Old connection versions hold hard-coded app credentials, the Created Or Updated trigger never fires on edits, and Find Or Create Record can return the wrong result.",
"bugs":[
B("P0","connection","Connection versions v1 to V9","Hard-coded Airtable app credentials sit in the old versions. Old published versions of List All Records, Get Record By ID, Update Record and Record Created Or Updated still point to them.","Rotate the app secret, delete v1 to V9, unpublish those old versions."),
B("P0","triggers","Record Created Or Updated","The live version only catches new records. Edits never fire.","Publish the fixed V12."),
B("P0","fields","Create New Base, Create Table","Tables and fields cannot be chosen. 34 field types are missing.","Add a fields list."),
B("P0","fields","Update Table","Five date-dependency fields are optional in the form but required by Airtable.","Make them required when the setting is on."),
B("P0","samples","Update Record","The description promises find by field and create if not found. The code only updates by ID.","Rewrite the description. Add a real upsert."),
B("P1","code","Find Or Create Record","An empty search returns the first 100 records, never creates, and says success. Used in 59 flows.","Require the search inputs. Use Airtable's upsert."),
B("P1","code","Find Or Create Record","A quote in the search value breaks the formula.","Escape quotes."),
B("P1","code","Delete Record","A Field and Value mode deletes the first match for good.","Keep one required Record ID."),
B("P1","code","List All Records","It loops over every page and returns a rebuilt list without the offset.","One request. Return data and message."),
B("P1","code","List All Records, Get Record By ID, Create Record, Delete Record, Create New Base, Create Table, List Views, Get View, Create Comment, List Comments","Hard-coded errors hide Airtable's own message.","Remove them."),
B("P1","code","List Tables in Base","The live V6 is a step back: no wrapper, raw list, no paging.","Go back to the V5 shape."),
B("P1","connection","List Views, Get View","The scope Airtable lists for views is not requested. May fail with 403. Not tested.","Test live, then add the scope if needed."),
B("P1","publish","Create a New Record (3 copies)","Published in name only: no live code and no connection.","Delete all three. Create Record covers it."),
B("P1","connection","Connection V15","The newest version has no renew code.","Keep V10. Delete V11 to V15."),
B("P1","limits","Connection and all actions","The limit of 5 requests a second per base is not stated.","Add it to the help and descriptions.",1),
B("P1","triggers","New Records Appear, Record Created Or Updated","No default poll window in the live versions, so a run can crash.","Default to 15 minutes."),
B("P1","triggers","Record Created Or Updated","The help makes users add a ModifiedOn field by hand, and it still does not work.","Remove the instruction."),
B("P2","dropdowns","List All Records, Create Record, Update Record, Find Or Create Record, Update Table","Yes or No fields are labelled True and False, and three selectors are invented.","Use Yes and No. Remove the invented selectors."),
B("P2","code","Update Comment, Delete Comment, Update Field","IDs are not URL-encoded in the live versions.","Encode them."),
B("P2","dropdowns","Update Table","The table ID is a dropdown.","Make it plain text."),
B("P2","publish","Plug","15 connection versions and about 20 junk drafts.","Keep V10. Delete the junk."),
B("P3","samples","Create New Base, Record Created Or Updated, New Records Appear","Names do not follow the pattern.","Create Base, New or Updated Record, New Record.")],
"dropdowns":[["Cell format, Sort direction, Update method","ok","All values present"],["Rescheduling mode","ok","3 of 3"],["Field types (Create New Base, Create Table)","bad","34 documented, 0 offered"],["Yes or No fields","bad","Labelled True and False"],["Bases dropdown","ok","Loaded 27 options in the dry run"],["Tables and Views dropdowns","bad","Not confirmed, rate limited"]],
"versions":{"current":"Web API v0, the only version. No shutdown date published.","rows":[["19 live actions and 2 live triggers","v0 on connection V10","Current"],["Old published versions of List All Records, Get Record By ID, Update Record, Record Created Or Updated","v0 on old connections v3 and V8","Legacy"],["Create a New Record (3 copies)","No connection","Mixed"]]},
"missing":[["Search or Find Record","4 of 4","High"],["Create or Update Record (upsert)","4 of 4","High"],["Create Multiple Records","4 of 4","High"],["Update Multiple Records","3 of 4","High"],["Trigger: new or updated record in a view","3 of 4","High"],["Raw API Request","3 of 4","High"],["Create Field","2 of 4","High"],["Deleted Record trigger","1 of 4","Medium"],["Upload Attachment","1 of 4","Medium"]],
"comp":"viaSocket 22 actions and 2 triggers. Zapier 24 items. Pipedream 27. n8n 9. Make 25."})

apps.append({"id":"vehdb","name":"VehDB","domain":"vehdb.com","reviewed":"2026-12-14","state":"Live, public","counts":{"actions":29,"triggers":0,"connections":1},"score":None,"areas":None,
"dry":{"status":"done","note":"All 29 actions pass with valid inputs. Empty forms on the four list actions fail, and two documented filter values return nothing."},
"line":"The plug runs, but the connection shows the API key, four forms fail when empty, and two filters silently return nothing.",
"bugs":[
B("P0","connection","Connection","The connection label shows the API key.","Use the team name from the account call."),
B("P1","limits","Connection and all 29 actions","The Free plan's 10 calls a minute and 100 a month are not stated.","Add them to the help and descriptions.",1),
B("P1","limits","Decode VINs In Batch","Help says up to 100 VINs, but the limit depends on the plan. Free allows 10.","Write: Free 10, Pro 25, Developer 100.",1),
B("P1","fields","List Cars, List Motorcycles, List Boats, List Tire Fitments","An empty form returns an error, and the form never says a filter is needed.","Put the rule in the help.",1),
B("P1","fields","List Car Models, List Motorcycle Models, List Boat Models","Make is required by the API but optional in the form.","Mark it required.",1),
B("P1","dropdowns","List Cars","The help example GASOLINE returns 0 results. The real value is GAS.","Fix the example. Add a dropdown from real values.",1),
B("P1","dropdowns","List Boats","The docs value Gas returns 0 results. The real value is Gasoline.","Use Gasoline, and tell VehDB its docs are wrong.",1),
B("P1","samples","All 29 actions","No sample on any action.","Save each dry-run output."),
B("P1","triggers","Plug","No triggers.","Build a recall trigger."),
B("P1","publish","Plug","Published with the dry run skipped.","Dry-run before publishing."),
B("P1","connection","Connection","The test call sets the Bearer header itself.","Remove it."),
B("P1","code","List Boats","A filter the user unticks can still be sent.","Send a filter only if it is ticked."),
B("P2","code","Get VIN Recalls","No clear result when the VIN is not found.","Return found false."),
B("P2","dropdowns","List Cars, List Motorcycles, Get Energy Prices","Market, Riding Type and State are typed by hand.","Make them dropdowns."),
B("P3","samples","List Motorcycles, List Boats, List Tire Fitments","Help uses car examples.","Use examples that fit.")],
"dropdowns":[["Yes or No fields (4)","ok","2 of 2"],["Market (List Cars)","bad","4 documented values, typed by hand"],["Riding Type (List Motorcycles)","bad","9 documented values, typed by hand"],["Fuel Type (List Cars, List Boats)","bad","Docs and real values differ"],["Make and Model","bad","Lists exist, fields are text"]],
"versions":{"current":"API v1, the only version","rows":[["All 29 actions","v1","Current"]]},
"missing":[["Check Tire DOT Code","API only","High"],["Get Motorcycle Complaints","API only","High"],["New Recall on My Vehicles trigger","API only","High"]],
"comp":"Not listed on Zapier, n8n or Pipedream. The API has 56 endpoints and the plug covers 29."})

apps.append({"id":"veabird","name":"Veabird","domain":"veabird.com","reviewed":"2026-12-14","state":"Live, public","counts":{"actions":20,"triggers":0,"connections":1},"score":None,"areas":None,
"dry":{"status":"none","note":"The dry run was declined, so nothing ran through the plug. Three findings were checked with direct calls to the free API."},
"line":"Two actions fail on an empty form, one has an invented field, and no action carries the credit the API asks for.",
"bugs":[
B("P0","fields","Get Travel Advisory","Country and Beach Resort are both optional, but an empty form fails.","Add a Look up by choice.",1),
B("P1","fields","Get Hurricane Season Odds","Beach Resort and Location are both optional, and an empty form fails.","Add a Locate By choice."),
B("P1","fields","Find Flights","Response Fields is not in the API. The plug invented it.","Remove it."),
B("P1","limits","All 20 actions","Veabird's terms are not stated: credit Data: Veabird, partner links, estimates only.","Add one line to each description."),
B("P1","dropdowns","Find Best Ski Resorts, Search Ski Resorts, Search Beach Resorts, Rank Beach Resorts, Find Better Nearby Beaches","Response Fields lists are incomplete and can drop the photo credit.","Add the missing keys."),
B("P2","fields","Rank Beach Resorts","Dates more than 16 days away need a filter, and the form does not say so.","Show the hint on both date fields.",1),
B("P2","fields","Find Best Ski Resorts","Travel Mode and Max Drive Hours are ignored without a Home airport.","Show them only after Home is filled."),
B("P2","fields","Get Weather Forecast, Get Long Range Weather Outlook","Elevation is text, the API wants a number.","Use a number field."),
B("P3","samples","Find Lodging, Search Ski Resorts, Search Beach Resorts","The Limit help has a broken sentence.","Write: Maximum 100.")],
"dropdowns":[["Ability, Travel Mode, Season Pass, Budget, Units","ok","All documented values present"],["Response Fields (5 actions)","bad","Incomplete lists"],["Find Flights Response Fields","bad","Not in the API"],["Resort dropdowns","ok","Right endpoint and search. Not run live"]],
"versions":{"current":"API 2.3.0, the only version","rows":[["All 20 actions","v1 path","Current"]]},
"missing":[],"comp":"Not listed on Zapier, n8n or Pipedream. All 20 API endpoints are built."})

apps.append({"id":"unfoldip","name":"UnfoldIP Patent Search","domain":"unfoldip.com","reviewed":"2026-12-13","state":"Live, public","counts":{"actions":1,"triggers":0,"connections":1},"score":None,"areas":None,
"dry":{"status":"done","note":"Five runs: empty form fails, a normal search passes, every field filled passes, a date with no type is ignored, a wrong date format fails."},
"line":"The one action works on a full form, but an empty form fails and a date filter can be silently ignored.",
"bugs":[
B("P0","connection","Connection","The connection label shows the API key.","Use a fixed label."),
B("P1","limits","Connection","1,000 calls a day for the whole account is not in the connection help, and each connection test uses one.","Add it."),
B("P1","fields","Search Patents","Nothing is required, but an empty form fails.","Say that one search field is needed.",1),
B("P1","fields","Search Patents","A date picked without its type is silently dropped, so results come back unfiltered.","Default the type to Exact.",1),
B("P1","connection","Connection","The test call sets the Bearer header itself.","Remove it."),
B("P2","fields","Search Patents","Exact dates are plain text. A wrong format gives a bare error.","Use a date field.",1),
B("P2","fields","Search Patents","18 date fields sit behind a multiselect called Additional Fields.","Show three clear date pairs."),
B("P3","publish","Plug","64 px logo.","Use a larger logo.")],
"dropdowns":[["Date type selectors","ok","Work, but need a default"],["Return Fields","ok","9 keys match the response"]],
"versions":{"current":"API v1, the only version","rows":[["Search Patents","v1","Current"]]},
"missing":[],"comp":"Not listed on Zapier, n8n or Pipedream. The API has one endpoint."})

apps.append({"id":"fundedlytics","name":"Fundedlytics","domain":"fundedlytics.com","reviewed":"2026-12-13","state":"Live, public","counts":{"actions":10,"triggers":3,"connections":2},"score":None,"areas":None,
"dry":{"status":"partial","note":"Empty forms pass on six actions. Two plan limits were confirmed with 403 errors. Four checks were blocked by the 10 calls a minute limit."},
"line":"The connection shows the API key, the default Days setting breaks on free keys, and three alert triggers merge many events into one run.",
"bugs":[
B("P0","connection","Connection","The connection label shows the API key.","Use a fixed label."),
B("P1","limits","Get Firm Daily Payouts","Empty Days sends 90, but a free key allows 30.","Default to 30.",1),
B("P1","limits","Connection and all actions","10 calls a minute and 100 a day are not stated.","Add the limits everywhere.",1),
B("P1","limits","List Firm Payouts","The Before field needs the Pro plan and the form does not enforce it.","Add a plan note to the description.",1),
B("P1","publish","New Firm Payout","The trigger is still unpublished on a public plug.","Fix and publish it."),
B("P1","triggers","Rule Change Alert, Deal Alert, Launch Alert","One delivery with many events becomes one run.","Split the events."),
B("P1","triggers","Launch Alert","The split exists in a draft but was lost in the published version.","Copy it into the live version."),
B("P1","connection","Connection","The test call sets the key header itself.","Remove it."),
B("P2","code","List Firms, List Firm Payouts, Get Firm Daily Payouts, List Latest Payouts, List Rule Changes, List Deals, List Launches","They return their own key names where data and message are expected.","Return data and message."),
B("P2","fields","List Rule Changes, List Launches, List Firm Payouts","Date fields are plain text.","Use date fields."),
B("P3","samples","Rule Change Alert, Deal Alert, Launch Alert","Names do not start with New.","New Rule Change, New Deal, New Launch.")],
"dropdowns":[["Firm dropdown","ok","Loaded 140 options"],["Order, Status, Kind, Asset","ok","Match the docs"]],
"versions":{"current":"API 1.0.0, the only version","rows":[["All actions and triggers","v1","Current"]]},
"missing":[["New Payout (all firms) trigger","API only","High"],["List Wallet Payouts","API only","High"]],
"comp":"Not listed on Zapier, n8n or Pipedream. The API has 30 endpoints and the plug covers 10."})

apps.append({"id":"zendesk-support","name":"Zendesk Support","domain":"zendesk.com","reviewed":"2026-12-13","state":"Live, public","counts":{"actions":38,"triggers":12,"connections":11},"score":None,"areas":None,
"dry":{"status":"none","note":"No Zendesk test account is connected, so nothing was run. Findings come from the code, the forms and Zendesk's docs."},
"line":"The connection can stop working after 30 minutes, one action can delete the wrong people, and four actions return wrong or incomplete data.",
"bugs":[
B("P0","connection","Connection V11","No code to renew an expired login.","Add the renew step."),
B("P0","connection","All actions and triggers","152 live versions still use the old connection v4. Only 4 use V11.","Move everything to V11."),
B("P0","code","Delete Customers","It searches by email and deletes every match, up to 100.","Delete one user by ID only."),
B("P0","code","Create or Update Customer","A filled Tags field is never sent.","Fix the field name in the code."),
B("P0","code","List Email Notifications","It calls the activities endpoint, so users see the wrong data.","Call the real endpoint."),
B("P0","code","Find Latest Ticket Comment","The live version returns every comment.","Ask for the one newest comment."),
B("P0","fields","List Group Memberships","The User ID and Group ID filters are ignored by Zendesk.","Use the per-user and per-group endpoints."),
B("P0","code","List Agents","It is a search. An empty form errors and results stop at 100.","Use the user list with a role filter."),
B("P1","limits","Connection and all actions","Rate limits and plan-only features are not stated.","Add them to the help and descriptions."),
B("P1","code","Update Ticket","The Tags field replaces all existing tags.","Rename it Replace Tags, or use add and remove."),
B("P1","code","Create or Update Organization","A blank update turns sharing off.","Remove the defaults."),
B("P1","code","Create Support Ticket","Fake values are used when fields are empty.","Remove them."),
B("P1","triggers","New Group Is Created","It fires on every edit, not only on new groups.","Filter on the created date."),
B("P1","triggers","New Ticket Created or Updated, New Customer Created or Updated","They read the whole history on every run.","Use the incremental export."),
B("P2","publish","Plug","About 20 junk drafts and overlapping trigger pairs.","Delete the junk. Keep one trigger per event."),
B("P3","samples","Get Tickets, Get Groups, Get Organizations, Get Users","They are lists but are named Get.","Rename to List.")],
"dropdowns":[["Sort options (Views, Automations, Triggers, Suspended Tickets)","bad","Some values are rejected by Zendesk"],["Single-choice filters","bad","Built as multiselect"],["Create ticket tags","bad","3 fixed choices"]],
"versions":{"current":"Support API v2","rows":[["Actions and triggers","v2 on old connection v4","Legacy"],["Connection v1","API token, ends 2027-04-30","Legacy"]]},
"missing":[["Search Tickets","3 of 3 read","High"],["Delete Ticket","2 of 3 read","High"],["New Comment on Ticket trigger","3 of 3 read","High"],["Create User, Update User","2 of 3 read","High"]],
"comp":"Zapier 20 actions and 13 triggers. Pipedream 33 and 10. n8n core operations. Make was not read for this review."})

apps.append({"id":"veritahire","name":"VeritaHire","domain":"veritahire.com","reviewed":"2026-12-13","state":"Live, public","counts":{"actions":15,"triggers":0,"connections":2},"score":None,"areas":None,
"dry":{"status":"done","note":"14 of 15 actions passed. Get Hiring Benchmark failed because the test job's role is not covered."},
"line":"The plug runs, but the connection shows the API key, there are no triggers, and several samples are guessed.",
"bugs":[
B("P0","connection","Connection","The connection label shows the API key.","Use the plan name."),
B("P1","connection","Connection","The test call sets the key header itself and has no error handling.","Remove the header and add try/catch."),
B("P1","triggers","Plug","No triggers, though new and closed jobs can be polled.","Build New Verified Job and Job Closed or Reopened."),
B("P1","publish","Plug","Published with the dry run skipped.","Dry-run before publishing."),
B("P1","fields","Get Hiring Benchmark","The first call often says the report is still building, and the action does not say so.","Explain it in the description."),
B("P1","limits","Get Hiring Benchmark","The covered roles are not listed, so other roles fail.","List the roles in the help.",1),
B("P2","samples","Get Hiring Signals, Get Hiring Market, Get Job Openings Index","Samples are guessed and their keys differ from the real output.","Save the dry-run output.",1),
B("P2","limits","Search Verified Jobs","Each run can spend 100 credits and there is no Limit field.","Add a Limit field."),
B("P3","samples","List Closed Jobs","Response Fields is offered for a 3-key response.","Remove it.")],
"dropdowns":[["Radius, Sort, Employment Type, Size, Organization Kind","ok","Match the docs"],["Remote (List Verified Jobs)","bad","Has an option the docs do not define"]],
"versions":{"current":"API 1.0.0, the only version","rows":[["All 15 actions","v1","Current"]]},
"missing":[["New Verified Job trigger","API only","High"],["Job Closed or Reopened trigger","API only","High"],["Create Job Alert","API only","Medium"]],
"comp":"Not listed on Zapier, n8n or Pipedream."})

apps.append({"id":"osiro","name":"Osiro","domain":"osiro.com","reviewed":"2026-12-12","state":"Live","counts":{"actions":None,"triggers":0,"connections":1},"score":None,"areas":None,
"dry":{"status":"partial","note":"Read actions ran. Write actions were not run. Create Lead with an empty body still waits for permission."},
"line":"Write actions have no required fields but still fail, and the request fields are not in the docs.",
"bugs":[
B("P0","fields","Create Lead","No field is required, so an empty form sends an empty body and the API errors.","Confirm the required fields and mark them."),
B("P0","fields","Update Lead","Fields and External IDs are both optional, but the code demands one of them.","Say so in the form."),
B("P0","fields","Update Lead Visibility","Everything except Lead ID is optional, so an empty body can be sent.","Mark the required body field."),
B("P0","connection","Connection","The connection label shows the API key.","Use an account value."),
B("P0","fields","Create Lead, Update Lead, Update Lead Visibility, Create Tag","The request fields are not in the docs. The plug guessed them.","Confirm them live or use one JSON body field."),
B("P1","samples","Update Lead Visibility","The help promises that an empty tag removes all tags, but the code never sends it.","Fix the help or add a Remove All Tags choice.")],
"dropdowns":[],"versions":None,"missing":[],"comp":"Earlier review. Full detail is in the report file."})

apps.append({"id":"osuite","name":"OSuite","domain":"osuite.ai","reviewed":"2026-12-12","state":"Public, all actions draft","counts":{"actions":9,"triggers":0,"connections":1},"score":None,"areas":None,
"dry":{"status":"done","note":"Read actions ran with the org's test connection."},
"line":"The plug is public but all 9 actions are drafts, so the listing is empty.",
"bugs":[
B("P0","publish","Plug","Public and published, but all 9 actions are drafts.","Fix, review, then publish the actions."),
B("P0","connection","Connection","The connection label shows the API key.","Use an account value."),
B("P1","samples","Get Governance Proof","The sample has a different shape from a default run.","Save the default run as the sample."),
B("P1","connection","Connection","The test call needs an admin key, so other users cannot connect.","Use a lighter endpoint or say so in the help."),
B("P1","dropdowns","Get Governance Proof","Format offers a value the API does not know.","Offer only the documented value."),
B("P1","fields","Register Identity","The Agent ID help does not say where the ID comes from, and no action lists it.","Fix the help.")],
"dropdowns":[],"versions":None,"missing":[],"comp":"Earlier review. Full detail is in the report file."})


# Review-time incidents (errors the agents hit while reviewing) and competitor counts (actions, triggers; None = not checked, 0 = not listed)
INC={
 "tender-radar":["The page loop was not run, to protect the 5,000 calls a day quota."],
 "todoist":["No Todoist test account is connected, so the dry run was skipped."],
 "airtable":["Airtable answered 429 Too many requests during the dry run (5 requests a second per base).","Old connection versions hold hard-coded credentials: flagged, values never shown."],
 "vehdb":["VehDB answered 429: the Free plan allows 10 calls a minute.","viaSocket stopped a large dry-run batch (CAP_STOP).","Empty list forms came back 422: a narrowing filter is required."],
 "veabird":["The dry run was declined, so three findings were checked with direct API calls."],
 "unfoldip":["Empty form came back 400.","A wrong date format came back 422 with a bare error."],
 "fundedlytics":["Fundedlytics answered 429: 10 calls a minute on the free key.","Two runs came back 403: the Pro plan is needed."],
 "zendesk-support":["No Zendesk test account is connected, so the dry run was skipped."],
 "veritahire":["Get Hiring Benchmark came back 422: the test job's role is not covered.","viaSocket stopped keyed actions run in one batch (CAP_STOP)."],
 "osiro":["Create Lead with an empty body still waits for permission to run."],
 "osuite":[]}
NL={"zapier":[0,0],"n8n":[0,0],"pipedream":[0,0],"make":None}
COMP={
 "todoist":{"zapier":[14,3],"n8n":[36,0],"pipedream":[45,8],"make":[39,1]},
 "airtable":{"zapier":[22,2],"n8n":[8,1],"pipedream":[19,8],"make":[23,2]},
 "zendesk-support":{"zapier":[20,13],"n8n":None,"pipedream":[33,10],"make":None},
 "osiro":{"zapier":None,"n8n":None,"pipedream":None,"make":None},
 "osuite":{"zapier":None,"n8n":None,"pipedream":None,"make":None}}
for a in apps:
    a["incidents"]=INC.get(a["id"],[])
    a["compCounts"]=COMP.get(a["id"],NL)
json.dumps(apps)
with open("api/seed-reviews.json","w") as f:
    f.write("[\n"+",\n".join(json.dumps(a,ensure_ascii=False) for a in apps)+"\n]\n")
print(len(apps),"apps",sum(len(a["bugs"]) for a in apps),"bugs")
for a in apps:
    if a["areas"]:
        print(a["name"], round(sum(a["areas"][k]*w for k,w in W)/100), a["score"])
