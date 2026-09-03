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
  Stack
} from "@mui/material";

function ContractList() {

  const [contracts, setContracts] = useState([]);

  useEffect(() => {
    loadContracts();
  }, []);

  const loadContracts = async () => {

    try {

      const response =
        await api.get("/contracts/");

      setContracts(
        response.data
      );

    } catch (error) {

      console.error(error);

    }
  };

  const deleteContract = async (
    contractId
  ) => {

    if (
      !window.confirm(
        "Delete this contract?"
      )
    ) {
      return;
    }

    try {

      await api.delete(
        `/contracts/${contractId}`
      );

      setContracts(
        contracts.filter(
          (contract) =>
            contract.contract_id !==
            contractId
        )
      );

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
        Contracts
      </Typography>

      <Paper>

        <Table>

          <TableHead>

            <TableRow>

              <TableCell>
                Contract ID
              </TableCell>

              <TableCell>
                Vendor ID
              </TableCell>

              <TableCell>
                File Name
              </TableCell>

              <TableCell>
                Version
              </TableCell>

              <TableCell>
                Upload Date
              </TableCell>

              <TableCell>
                Actions
              </TableCell>

            </TableRow>

          </TableHead>

          <TableBody>

            {contracts.map(
              (contract) => (

                <TableRow
                  key={
                    contract.contract_id
                  }
                >

                  <TableCell>
                    {
                      contract.contract_id
                    }
                  </TableCell>

                  <TableCell>
                    {
                      contract.vendor_id
                    }
                  </TableCell>

                  <TableCell>
                    {
                      contract.file_name
                    }
                  </TableCell>

                  <TableCell>
                    {
                      contract.version
                    }
                  </TableCell>

                  <TableCell>
                    {
                      contract.upload_date
                    }
                  </TableCell>

                  <TableCell>

                    <Stack
                      direction="row"
                      spacing={1}
                    >

                      <Button
                        color="error"
                        variant="outlined"
                        onClick={() =>
                          deleteContract(
                            contract.contract_id
                          )
                        }
                      >
                        Delete
                      </Button>

                    </Stack>

                  </TableCell>

                </TableRow>

              )
            )}

          </TableBody>

        </Table>

      </Paper>

    </Container>
  );
}

export default ContractList;