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
  TableBody
} from "@mui/material";

function KPIList() {

  const [kpis, setKpis] = useState([]);

  useEffect(() => {
    loadKPIs();
  }, []);

  const loadKPIs = async () => {
    try {
      const response = await api.get("/kpis/");
      setKpis(response.data);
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
        Vendor KPI Performance
      </Typography>

      <Paper>

        <Table>

          <TableHead>
            <TableRow>

              <TableCell>
                Vendor ID
              </TableCell>

              <TableCell>
                Delivery Performance (%)
              </TableCell>

              <TableCell>
                Quality Score (%)
              </TableCell>

              <TableCell>
                SLA Compliance (%)
              </TableCell>

              <TableCell>
                Evaluation Date
              </TableCell>

            </TableRow>
          </TableHead>

          <TableBody>

            {kpis.map((kpi) => (

              <TableRow key={kpi.kpi_id}>

                <TableCell>
                  {kpi.vendor_id}
                </TableCell>

                <TableCell>
                  {kpi.delivery_performance}%
                </TableCell>

                <TableCell>
                  {kpi.quality_score}%
                </TableCell>

                <TableCell>
                  {kpi.sla_compliance}%
                </TableCell>

                <TableCell>
                  {kpi.evaluation_date}
                </TableCell>

              </TableRow>

            ))}

          </TableBody>

        </Table>

      </Paper>

    </Container>
  );
}

export default KPIList;