import { Box } from "@mui/material";

const MainLayout = ({ left, right }) => {
  return (
    <Box
      sx={{
        display: "grid",
        gridTemplateColumns: "1fr 1fr",
        gap: 3,
        padding: 3,
        height: "calc(100vh - 90px)",
        background: "#f5f7fb",
      }}
    >
      {left}
      {right}
    </Box>
  );
};

export default MainLayout;