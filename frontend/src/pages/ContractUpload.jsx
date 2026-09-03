import {
  Container,
  Typography,
  Paper,
  Button,
  Stack,
  MenuItem,
  TextField
} from "@mui/material";

import { useState, useEffect } from "react";
import api from "../api/vendorApi";

function ContractUpload() {

  const [vendors, setVendors] = useState([]);

  const [vendorId, setVendorId] = useState("");

  const [version, setVersion] = useState(1);

  const [file, setFile] = useState(null);

  useEffect(() => {
    loadVendors();
  }, []);

  const loadVendors = async () => {
    try {

      const response =
        await api.get("/vendors/");

      setVendors(
        response.data
      );

    } catch (error) {
      console.error(error);
    }
  };

  const handleUpload = async () => {

    if (!vendorId || !file || !version) {

      alert(
        "Select vendor, enter version, and select file"
      );

      return;
    }

    try {

      const formData =
        new FormData();

      formData.append(
        "vendor_id",
        vendorId
      );

      formData.append(
        "version",
        version
      );

      formData.append(
        "file",
        file
      );

      const response =
        await api.post(
          "/contracts/upload",
          formData,
          {
            headers: {
              "Content-Type":
                "multipart/form-data"
            }
          }
        );

      alert(
        response.data.message
      );

      setVendorId("");
      setVersion(1);
      setFile(null);

    } catch (error) {

      console.error(error);

      alert(
        "Upload failed"
      );
    }
  };

  return (
    <Container
      maxWidth="sm"
      sx={{ mt: 5 }}
    >

      <Paper sx={{ p: 4 }}>

        <Typography
          variant="h4"
          gutterBottom
        >
          Upload Contract
        </Typography>

        <Stack spacing={3}>

          <TextField
            select
            label="Vendor"
            value={vendorId}
            onChange={(e) =>
              setVendorId(
                e.target.value
              )
            }
          >

            {vendors.map(
              (vendor) => (

                <MenuItem
                  key={
                    vendor.vendor_id
                  }
                  value={
                    vendor.vendor_id
                  }
                >
                  {vendor.vendor_name}
                </MenuItem>

              )
            )}

          </TextField>

          <TextField
            label="Contract Version"
            type="number"
            value={version}
            onChange={(e) =>
              setVersion(
                e.target.value
              )
            }
            inputProps={{
              min: 1
            }}
          />

          <Button
            variant="outlined"
            component="label"
          >
            Select Contract

            <input
              hidden
              type="file"
              onChange={(e) =>
                setFile(
                  e.target.files[0]
                )
              }
            />

          </Button>

          {file && (

            <Typography>

              Selected:
              {" "}
              {file.name}

            </Typography>

          )}

          <Button
            variant="contained"
            onClick={
              handleUpload
            }
          >
            Upload Contract
          </Button>

        </Stack>

      </Paper>

    </Container>
  );
}

export default ContractUpload;