# Avian Recognition System

Welcome to the **Avian Recognition System**, a seamless integration of deep learning and web technology designed to identify bird species with precision. This project leverages a refined machine learning model to distinguish between various avian species, wrapped in a user-friendly Flask interface.

## Getting Started

To embark on your journey with this application, please ensure your environment is prepared by installing the necessary dependencies.

### Installation

Execute the following command to install the required Python packages:

```bash
pip install -r requirements.txt
```

### Usage

Once the dependencies are in place, navigate to the user interface directory and initiate the application:

```bash
cd UI
flask run
```

This will launch the web server. Navigate to the provided local URL in your browser to interact with the system.

## Important Considerations

**Scope of Recognition**: Please be advised that the underlying model has been exclusively trained on a dataset of bird imagery. Consequently, its predictive capabilities are specialized; it is not calibrated to recognize other animals or objects.

**Sample Data**: To facilitate your initial exploration, a curated selection of test images is available in the `data/test` directory. We invite you to use these samples to evaluate the model's performance.
