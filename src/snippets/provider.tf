terraform {
  required_providers {
    geoserver = {
      source = "geoform-io/geoserver"
    }
  }
}

# Credentials: GEOSERVER_URL, GEOSERVER_USERNAME
# and GEOSERVER_PASSWORD
provider "geoserver" {}
