resource "geoserver_workspace" "demo" {
  name = "demo"
}

resource "geoserver_postgis_datastore" "pg" {
  workspace = geoserver_workspace.demo.name
  name      = "pg"
  host      = "db"
  database  = "geoform"
  schema    = "geodata"
  user      = "geouser"
  password  = var.pg_password
}

resource "geoserver_featuretype" "cities" {
  workspace = geoserver_workspace.demo.name
  datastore = geoserver_postgis_datastore.pg.name
  name      = "cities"
  title     = "Cities"
  srs       = "EPSG:4326"
}
