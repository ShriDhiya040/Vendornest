import {
  AppBar,
  Toolbar,
  Button
} from "@mui/material";

import { Link } from "react-router-dom";

function Navbar() {
  return (
    <AppBar position="static">

      <Toolbar>

        <Button
          color="inherit"
          component={Link}
          to="/"
        >
          DASHBOARD
        </Button>

        <Button
          color="inherit"
          component={Link}
          to="/vendors"
        >
          VENDORS
        </Button>

        <Button
          color="inherit"
          component={Link}
          to="/add-vendor"
        >
          ADD VENDOR
        </Button>

        <Button
          color="inherit"
          component={Link}
          to="/upload"
        >
          UPLOAD CONTRACT
        </Button>

        <Button
          color="inherit"
          component={Link}
          to="/contracts"
        >
          CONTRACTS
        </Button>

        <Button
          color="inherit"
          component={Link}
          to="/kpis"
        >
          KPI PERFORMANCE
        </Button>

      </Toolbar>

    </AppBar>
  );
}

export default Navbar;