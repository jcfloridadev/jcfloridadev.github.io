# -----------------------------------------------------------------------------
# CS 340 Client/Server Development
# Project Two - Grazioso Salvare Dashboard
# updated for CS-499 enhancement: Milestone Four, Enhancement Three - Databases
# Module Seven: Final Project Submission and ePortfolio Preparation
# Final documentation review: preserve the approved enhancement and clarify its purpose.
# Developer: Justin Carlo Florida | Version: 2.0
#
# Developer: Justin Carlo Florida
#
# This dashboard connects to the Austin Animal Center MongoDB database through
# the AnimalShelter CRUD Python module. The application allows Grazioso Salvare
# users to filter dogs by rescue type and dynamically updates the data table,
# breed distribution chart, and geolocation map based on the selected filter.
# -----------------------------------------------------------------------------

# updated for CS-499 enhancement: Use the supported Dash app instead of
# the Codio-specific JupyterDash package.
from dash import Dash

# Import Dash components used to build the dashboard interface.
import dash_leaflet as dl
from dash import dcc, html
from dash import dash_table
from dash.dependencies import Input, Output

# Import Plotly Express for the dashboard chart.
import plotly.express as px

# Import supporting Python libraries.
import base64
import json
import os
from pathlib import Path
import pandas as pd

# Import the AnimalShelter CRUD class used to communicate with MongoDB.
from CRUD_Python_Module import AnimalShelter


# updated for CS-499 enhancement: Removed Codio proxy configuration.


# =============================================================================
# Data Manipulation / Model
# =============================================================================

# updated for CS-499 enhancement: Reuse the new CRUD connection settings.
# Local development does not require a hardcoded username/password.
# For a secured MongoDB server, configure MONGO_USERNAME/MONGO_PASSWORD.
db = AnimalShelter()

# added for CS-499 enhancement: Limit documents sent to the browser.
# The full 173,775-record dataset remains in MongoDB. Table and chart
# display only the first 500 matching documents for responsive performance.
DISPLAY_LIMIT = 500

def fetch_dashboard_records(query):
    # added for CS-499 enhancement: MongoDB filters records on the server.
    # Exclude ObjectId and convert dates to JSON-compatible ISO strings.
    cursor = db.collection.find(query, {"_id": 0}).limit(DISPLAY_LIMIT)
    items = list(cursor)
    if not items:
        return []
    frame = pd.DataFrame.from_records(items)
    return json.loads(frame.to_json(orient="records", date_format="iso"))

# updated for CS-499 enhancement: Populate initial view with a bounded page.
initial_records = fetch_dashboard_records({})
df = pd.DataFrame.from_records(initial_records)


# =============================================================================
# Dashboard Layout / View
# =============================================================================

# updated for CS-499 enhancement: Create a modern Dash application.
app = Dash(__name__)


# -------------------------------------------------------------------------
# Grazioso Salvare Logo
# -------------------------------------------------------------------------

# updated for CS-499 enhancement: Logo is optional when restoring from
# Codio because the original logo image may not be available locally.
image_filename = Path("Grazioso Salvare Logo.png")
encoded_image = None
if image_filename.is_file():
    encoded_image = base64.b64encode(image_filename.read_bytes()).decode()

# added for CS-499 enhancement: Keep the original image behavior if available.
logo_component = (html.Img(
    src="data:image/png;base64,{}".format(encoded_image),
    style={"height": "120px", "marginBottom": "10px"}
) if encoded_image else html.H3("Grazioso Salvare"))


# -------------------------------------------------------------------------
# Dashboard User Interface
# -------------------------------------------------------------------------

app.layout = html.Div([

    # Display the clickable Grazioso Salvare logo, dashboard title,
    # and developer identifier at the top of the page.
    html.Center([

        # The Dashboard Specifications Document requires the Grazioso
        # Salvare logo to link to the client's home page.
        # updated for CS-499 enhancement: Fallback text when logo is missing.
        html.A(logo_component, href="https://www.snhu.edu", target="_blank"),

        # Dashboard title.
        html.H1("Grazioso Salvare Rescue Dashboard"),

        # Unique developer identifier required by Project Two.
        html.H4("Developer: Justin Carlo Florida")
    ]),

    html.Hr(),

    # ---------------------------------------------------------------------
    # Rescue Type Filtering Options
    # ---------------------------------------------------------------------

    html.Div([
        html.H3("Select Rescue Type:"),

        # RadioItems provides four intuitive options for filtering the
        # dashboard according to Grazioso Salvare's rescue requirements.
        dcc.RadioItems(
            id="filter-type",

            options=[
                {
                    "label": "Water Rescue",
                    "value": "water"
                },
                {
                    "label": "Mountain or Wilderness Rescue",
                    "value": "wilderness"
                },
                {
                    "label": "Disaster or Individual Tracking",
                    "value": "disaster"
                },
                {
                    "label": "Reset",
                    "value": "reset"
                }
            ],

            # Reset is the default option so the dashboard initially shows
            # the complete, unfiltered Austin Animal Center data set.
            value="reset",

            # Display the radio buttons horizontally for easier navigation.
            labelStyle={
                "display": "inline-block",
                "marginRight": "25px"
            },

            style={
                "marginBottom": "15px"
            }
        )
    ]),

    html.Hr(),

    # ---------------------------------------------------------------------
    # Interactive Data Table
    # ---------------------------------------------------------------------

    dash_table.DataTable(
        id="datatable-id",

        # Create the table columns from the MongoDB data fields.
        columns=[
            {
                "name": column,
                "id": column,
                "deletable": False,
                "selectable": True
            }
            for column in df.columns
        ],

        # updated for CS-499 enhancement: Display a bounded initial sample.
        data=initial_records,

        # Allow only one animal to be selected at a time because the
        # geolocation map displays one selected animal.
        row_selectable="single",

        # Select the first row by default so the map has an animal to display.
        selected_rows=[0],

        # Allow users to sort columns directly in the dashboard.
        sort_action="native",

        # Allow users to perform additional native DataTable filtering.
        filter_action="native",

        # Use native pagination to keep the table manageable.
        page_action="native",
        page_size=10,

        # Allow horizontal scrolling when the table contains many columns.
        style_table={
            "overflowX": "auto"
        },

        # Improve readability of individual table cells.
        style_cell={
            "textAlign": "left",
            "minWidth": "100px",
            "width": "150px",
            "maxWidth": "200px",
            "whiteSpace": "normal"
        },

        # Make the column headers visually distinct.
        style_header={
            "fontWeight": "bold",
            "textAlign": "center"
        }
    ),

    html.Br(),
    html.Hr(),

    # ---------------------------------------------------------------------
    # Chart and Geolocation Map
    # ---------------------------------------------------------------------
    # The two dashboard visualizations are displayed side-by-side.

    html.Div(
        className="row",

        style={
            "display": "flex",
            "gap": "20px"
        },

        children=[

            # Plotly chart container.
            html.Div(
                id="graph-id",
                className="col s12 m6",
                style={
                    "width": "50%"
                }
            ),

            # Dash Leaflet geolocation map container.
            html.Div(
                id="map-id",
                className="col s12 m6",
                style={
                    "width": "50%"
                }
            )
        ]
    )
])


# =============================================================================
# Interaction Between Components / Controller
# =============================================================================


# -------------------------------------------------------------------------
# Rescue Type Filter Callback
# -------------------------------------------------------------------------
# This callback receives the rescue option selected by the user, constructs
# the corresponding MongoDB query, sends the query through the AnimalShelter
# CRUD module, and returns the matching records to the DataTable.
#
# MongoDB performs the filtering. The complete collection is NOT retrieved
# first and then filtered with Pandas/Python.
# -------------------------------------------------------------------------

@app.callback(
    Output("datatable-id", "data"),
    [Input("filter-type", "value")]
)
def update_dashboard(filter_type):
    """Return MongoDB records matching the selected rescue category."""

    # ---------------------------------------------------------------------
    # Water Rescue
    # ---------------------------------------------------------------------
    # Preferred breeds:
    #   Labrador Retriever Mix
    #   Chesapeake Bay Retriever
    #   Newfoundland
    #
    # Preferred sex:
    #   Intact Female
    #
    # Training age:
    #   26 through 156 weeks
    if filter_type == "water":

        query = {
            "animal_type": "Dog",

            "breed": {
                "$in": [
                    "Labrador Retriever Mix",
                    "Chesapeake Bay Retriever",
                    "Newfoundland"
                ]
            },

            "sex_upon_outcome": "Intact Female",

            "age_upon_outcome_in_weeks": {
                "$gte": 26,
                "$lte": 156
            }
        }

    # ---------------------------------------------------------------------
    # Mountain or Wilderness Rescue
    # ---------------------------------------------------------------------
    # Preferred breeds:
    #   German Shepherd
    #   Alaskan Malamute
    #   Old English Sheepdog
    #   Siberian Husky
    #   Rottweiler
    #
    # Preferred sex:
    #   Intact Male
    #
    # Training age:
    #   26 through 156 weeks
    elif filter_type == "wilderness":

        query = {
            "animal_type": "Dog",

            "breed": {
                "$in": [
                    "German Shepherd",
                    "Alaskan Malamute",
                    "Old English Sheepdog",
                    "Siberian Husky",
                    "Rottweiler"
                ]
            },

            "sex_upon_outcome": "Intact Male",

            "age_upon_outcome_in_weeks": {
                "$gte": 26,
                "$lte": 156
            }
        }

    # ---------------------------------------------------------------------
    # Disaster or Individual Tracking
    # ---------------------------------------------------------------------
    # Preferred breeds:
    #   Doberman Pinscher
    #   German Shepherd
    #   Golden Retriever
    #   Bloodhound
    #   Rottweiler
    #
    # Preferred sex:
    #   Intact Male
    #
    # Training age:
    #   20 through 300 weeks
    elif filter_type == "disaster":

        query = {
            "animal_type": "Dog",

            "breed": {
                "$in": [
                    "Doberman Pinscher",
                    "German Shepherd",
                    "Golden Retriever",
                    "Bloodhound",
                    "Rottweiler"
                ]
            },

            "sex_upon_outcome": "Intact Male",

            "age_upon_outcome_in_weeks": {
                "$gte": 20,
                "$lte": 300
            }
        }

    # ---------------------------------------------------------------------
    # Reset
    # ---------------------------------------------------------------------
    # An empty query returns all records and restores the dashboard to its
    # original, unfiltered state.
    else:
        query = {}

    # updated for CS-499 enhancement: Apply MongoDB query and transfer at
    # most DISPLAY_LIMIT JSON-safe records, preserving all stored records.
    return fetch_dashboard_records(query)


# -------------------------------------------------------------------------
# Dynamic Breed Distribution Chart
# -------------------------------------------------------------------------
# This callback receives the DataTable's CURRENT visible data rather than the
# original global DataFrame. Therefore, the chart automatically changes when
# the rescue filter changes or when the user uses DataTable filtering.
# -------------------------------------------------------------------------

@app.callback(
    Output("graph-id", "children"),
    [Input("datatable-id", "derived_virtual_data")]
)
def update_graphs(viewData):
    """Create a pie chart from the animals currently displayed in the table."""

    # Prevent the chart callback from failing if no animals match a filter.
    if not viewData:
        return [
            html.Div([
                html.H3("Breed Distribution"),
                html.P("No animals match the current filter.")
            ])
        ]

    # Convert the current DataTable records into a DataFrame.
    dff = pd.DataFrame.from_dict(viewData)

    # added for CS-499 enhancement: Handle absent breed data gracefully.
    if "breed" not in dff.columns:
        return [html.P("Breed data is unavailable.")]

    # Create a pie chart that shows the distribution of breeds among the
    # animals currently available in the filtered DataTable.
    figure = px.pie(
        dff,
        names="breed",
        title="Breed Distribution for Selected Rescue Type"
    )

    # Return the Plotly graph to the dashboard.
    return [
        dcc.Graph(
            figure=figure
        )
    ]


# -------------------------------------------------------------------------
# DataTable Selected Column Styling
# -------------------------------------------------------------------------
# Highlight a column when the user selects its header.
# -------------------------------------------------------------------------

@app.callback(
    Output("datatable-id", "style_data_conditional"),
    [Input("datatable-id", "selected_columns")]
)
def update_styles(selected_columns):
    """Highlight selected DataTable columns."""

    # selected_columns can be empty, so return no styling in that case.
    if not selected_columns:
        return []

    return [
        {
            "if": {
                "column_id": column
            },
            "background_color": "#D2F3FF"
        }
        for column in selected_columns
    ]


# -------------------------------------------------------------------------
# Dynamic Geolocation Map
# -------------------------------------------------------------------------
# derived_virtual_data represents the records currently displayed in the
# DataTable after rescue filters, native table filters, and sorting.
#
# derived_virtual_selected_rows contains the currently selected row index.
# Because row_selectable="single", only one row can be selected at a time.
# -------------------------------------------------------------------------

@app.callback(
    Output("map-id", "children"),
    [
        Input("datatable-id", "derived_virtual_data"),
        Input("datatable-id", "derived_virtual_selected_rows")
    ]
)
def update_map(viewData, index):
    """Display the location of the selected animal on a Dash Leaflet map."""

    # Do not try to create a marker if the DataTable contains no records.
    if not viewData:
        return [
            html.Div([
                html.H3("Animal Location"),
                html.P("No animal location is available for this filter.")
            ])
        ]

    # Convert the current DataTable data into a DataFrame.
    dff = pd.DataFrame.from_dict(viewData)

    # selected_rows may be an empty list rather than None.
    # When nothing has been manually selected, use the first visible row.
    if not index:
        row = 0
    else:
        row = index[0]

    # Make sure the selected row remains within the current filtered data.
    # This can occur when the rescue filter changes after a row was selected.
    if row >= len(dff):
        row = 0

    # added for CS-499 enhancement: The publicly downloaded Austin Outcomes
    # CSV does not include animal coordinates. Never create fake map markers.
    if not {"location_lat", "location_long"}.issubset(dff.columns):
        return [html.Div([
            html.H3("Animal Location"),
            html.P("Location data is not available in the public dataset.")
        ])]

    # updated for CS-499 enhancement: Safely validate optional coordinates.
    latitude = pd.to_numeric(dff.iloc[row]["location_lat"], errors="coerce")
    longitude = pd.to_numeric(dff.iloc[row]["location_long"], errors="coerce")
    if pd.isna(latitude) or pd.isna(longitude) or not (-90 <= latitude <= 90 and -180 <= longitude <= 180):
        return [html.Div([
            html.H3("Animal Location"),
            html.P("No verified coordinates for the selected animal.")
        ])]

    # Retrieve descriptive information for the marker.
    animal_name = dff.iloc[row]["name"]
    animal_breed = dff.iloc[row]["breed"]
    animal_id = dff.iloc[row]["animal_id"]

    # Center the map on the Austin, Texas region and place a marker at the
    # selected animal's shelter location.
    return [
        dl.Map(
            style={
                "width": "100%",
                "height": "500px"
            },

            center=[30.75, -97.48],
            zoom=10,

            children=[

                # OpenStreetMap base map layer.
                dl.TileLayer(
                    id="base-layer-id"
                ),

                # Marker representing the currently selected animal.
                dl.Marker(
                    position=[
                        latitude,
                        longitude
                    ],

                    children=[

                        # Show the breed when the user hovers over the marker.
                        dl.Tooltip(
                            animal_breed
                        ),

                        # Show additional animal information when the marker
                        # is selected.
                        dl.Popup([
                            html.H3("Animal Information"),
                            html.P(
                                "Animal ID: {}".format(animal_id)
                            ),
                            html.P(
                                "Name: {}".format(animal_name)
                            ),
                            html.P(
                                "Breed: {}".format(animal_breed)
                            )
                        ])
                    ]
                )
            ]
        )
    ]


# =============================================================================
# Run Dashboard
# =============================================================================
# Run the Dash application inside the Jupyter/Codio environment.
# If port 8050 is unavailable because another dashboard is already running,
# stop the previous server or restart the Jupyter kernel before running again.

# updated for CS-499 enhancement: Run a local Dash server, no Codio proxy.
# In VS Code notebooks, open http://127.0.0.1:8050 in your browser.
app.run(debug=False, host="127.0.0.1", port=8050)
