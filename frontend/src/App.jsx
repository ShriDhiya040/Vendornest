import { BrowserRouter, Routes, Route } from "react-router-dom";

import Navbar from "./components/Navbar";

import Dashboard from "./pages/Dashboard";
import VendorList from "./pages/VendorList";
import VendorForm from "./pages/VendorForm";
import ContractUpload from "./pages/ContractUpload";
import ContractList from "./pages/ContractList";

function App() {
  return (
    <BrowserRouter>

      <Navbar />

      <Routes>

        <Route
          path="/"
          element={<Dashboard />}
        />

        <Route
          path="/vendors"
          element={<VendorList />}
        />

        <Route
          path="/add-vendor"
          element={<VendorForm />}
        />

        <Route
          path="/upload"
          element={<ContractUpload />}
        />

        <Route
          path="/contracts"
          element={<ContractList />}
        />

      </Routes>

    </BrowserRouter>
  );
}

export default App;