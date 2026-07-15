import { useState } from "react";
import api from "../api/vendorApi";

import {
  Container,
  Typography,
  Paper,
  TextField,
  Button,
  Stack
} from "@mui/material";

function VendorForm() {
  const [vendor, setVendor] = useState({
    vendor_name: "",
    category: "",
    contact_person: "",
    email: "",
    phone: ""
  });

  const handleChange = (e) => {
    setVendor({
      ...vendor,
      [e.target.name]: e.target.value
    });
  };

  const handleSubmit = async (e) => {
    e.preventDefault();

    try {
      await api.post("/vendors/", vendor);

      alert("Vendor Created Successfully");

      setVendor({
        vendor_name: "",
        category: "",
        contact_person: "",
        email: "",
        phone: ""
      });

    } catch (error) {
      console.error(error);
      alert("Failed to create vendor");
    }
  };

  return (
    <Container maxWidth="sm" sx={{ mt: 5 }}>

      <Paper sx={{ p: 4 }}>

        <Typography
          variant="h4"
          gutterBottom
        >
          Add Vendor
        </Typography>

        <form onSubmit={handleSubmit}>

          <Stack spacing={2}>

            <TextField
              label="Vendor Name"
              name="vendor_name"
              value={vendor.vendor_name}
              onChange={handleChange}
              required
            />

            <TextField
              label="Category"
              name="category"
              value={vendor.category}
              onChange={handleChange}
              required
            />

            <TextField
              label="Contact Person"
              name="contact_person"
              value={vendor.contact_person}
              onChange={handleChange}
            />

            <TextField
              label="Email"
              name="email"
              value={vendor.email}
              onChange={handleChange}
            />

            <TextField
              label="Phone"
              name="phone"
              value={vendor.phone}
              onChange={handleChange}
            />

            <Button
              type="submit"
              variant="contained"
            >
              Create Vendor
            </Button>

          </Stack>

        </form>

      </Paper>

    </Container>
  );
}

export default VendorForm;