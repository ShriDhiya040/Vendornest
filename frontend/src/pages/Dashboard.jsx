import { Container, Typography } from "@mui/material";

function Dashboard() {
  return (
    <Container sx={{ mt: 4 }}>
      <Typography variant="h3">
        VendorNest
      </Typography>

      <Typography variant="h6" sx={{ mt: 2 }}>
        Vendor Management Portal
      </Typography>
    </Container>
  );
}

export default Dashboard;