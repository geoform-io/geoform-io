terraform {
  required_providers {
    geoserver = {
      source  = "geoform-io/geoserver"
      version = "~> 0.1.2"
    }
  }
}

# Credentials: GEOSERVER_URL, GEOSERVER_USERNAME
# and GEOSERVER_PASSWORD
provider "geoserver" {}
