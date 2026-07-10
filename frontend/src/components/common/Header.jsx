import { AppBar, Toolbar, Typography } from "@mui/material";

const Header = () => {
  return (
    <AppBar
      position="static"
      elevation={2}
      sx={{
        backgroundColor: "#1976d2",
      }}
    >
      <Toolbar>
        <Typography variant="h6" fontWeight="bold">
          AI-First CRM | HCP Interaction Module
        </Typography>
      </Toolbar>
    </AppBar>
  );
};

export default Header;