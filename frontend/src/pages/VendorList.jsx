import { useEffect, useState } from "react";
import api from "../api/vendorApi";

import {
  Container,
  Typography,
  Paper,
  Table,
  TableHead,
  TableRow,
  TableCell,
  TableBody,
  Button,
  Stack,
  Dialog,
  DialogTitle,
  DialogContent,
  DialogActions,
  TextField
} from "@mui/material";

function VendorList() {
  const [vendors, setVendors] = useState([]);

  const [open, setOpen] = useState(false);

  const [selectedVendor, setSelectedVendor] = useState({
    vendor_id: "",
    vendor_name: "",
    category: "",
    contact_person: "",
    email: "",
    phone: ""
  });

  useEffect(() => {
    loadVendors();
  }, []);

  const loadVendors = async () => {
    try {
      const response = await api.get("/vendors/");
      setVendors(response.data);
    } catch (error) {
      console.error(error);
    }
  };

  const deleteVendor = async (vendorId) => {
    if (!window.confirm("Delete this vendor?")) {
      return;
    }

    try {
      await api.delete(`/vendors/${vendorId}`);

      setVendors(
        vendors.filter(
          (vendor) => vendor.vendor_id !== vendorId
        )
      );
    } catch (error) {
      console.error(error);
    }
  };

  const openEditDialog = (vendor) => {
    setSelectedVendor(vendor);
    setOpen(true);
  };

  const closeDialog = () => {
    setOpen(false);
  };

  const handleChange = (e) => {
    setSelectedVendor({
      ...selectedVendor,
      [e.target.name]: e.target.value
    });
  };

  const updateVendor = async () => {
    try {
      await api.put(
        `/vendors/${selectedVendor.vendor_id}`,
        selectedVendor
      );

      await loadVendors();

      setOpen(false);

      alert("Vendor updated successfully");
    } catch (error) {
      console.error(error);
    }
  };

  return (
    <Container sx={{ mt: 4 }}>

      <Typography
        variant="h4"
        gutterBottom
      >
        Vendor List
      </Typography>

      <Paper>

        <Table>

          <TableHead>
            <TableRow>
              <TableCell>ID</TableCell>
              <TableCell>Name</TableCell>
              <TableCell>Category</TableCell>
              <TableCell>Contact Person</TableCell>
              <TableCell>Email</TableCell>
              <TableCell>Phone</TableCell>
              <TableCell>Actions</TableCell>
            </TableRow>
          </TableHead>

          <TableBody>

            {vendors.map((vendor) => (

              <TableRow key={vendor.vendor_id}>

                <TableCell>{vendor.vendor_id}</TableCell>

                <TableCell>{vendor.vendor_name}</TableCell>

                <TableCell>{vendor.category}</TableCell>

                <TableCell>{vendor.contact_person}</TableCell>

                <TableCell>{vendor.email}</TableCell>

                <TableCell>{vendor.phone}</TableCell>

                <TableCell>

                  <Stack
                    direction="row"
                    spacing={1}
                  >

                    <Button
                      variant="contained"
                      size="small"
                      onClick={() =>
                        openEditDialog(vendor)
                      }
                    >
                      Edit
                    </Button>

                    <Button
                      variant="outlined"
                      color="error"
                      size="small"
                      onClick={() =>
                        deleteVendor(vendor.vendor_id)
                      }
                    >
                      Delete
                    </Button>

                  </Stack>

                </TableCell>

              </TableRow>

            ))}

          </TableBody>

        </Table>

      </Paper>

      <Dialog
        open={open}
        onClose={closeDialog}
        maxWidth="sm"
        fullWidth
      >

        <DialogTitle>
          Edit Vendor
        </DialogTitle>

        <DialogContent>

          <Stack spacing={2} sx={{ mt: 1 }}>

            <TextField
              label="Vendor Name"
              name="vendor_name"
              value={selectedVendor.vendor_name}
              onChange={handleChange}
            />

            <TextField
              label="Category"
              name="category"
              value={selectedVendor.category}
              onChange={handleChange}
            />

            <TextField
              label="Contact Person"
              name="contact_person"
              value={selectedVendor.contact_person}
              onChange={handleChange}
            />

            <TextField
              label="Email"
              name="email"
              value={selectedVendor.email}
              onChange={handleChange}
            />

            <TextField
              label="Phone"
              name="phone"
              value={selectedVendor.phone}
              onChange={handleChange}
            />

          </Stack>

        </DialogContent>

        <DialogActions>

          <Button onClick={closeDialog}>
            Cancel
          </Button>

          <Button
            variant="contained"
            onClick={updateVendor}
          >
            Save
          </Button>

        </DialogActions>

      </Dialog>

    </Container>
  );
}

export default VendorList;