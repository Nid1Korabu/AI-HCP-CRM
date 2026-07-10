import {
  Paper,
  Typography,
  Divider,
  Box,
} from "@mui/material";

import PersonIcon from "@mui/icons-material/Person";
import EventIcon from "@mui/icons-material/Event";
import ChatIcon from "@mui/icons-material/Chat";
import MedicationIcon from "@mui/icons-material/Medication";
import MoodIcon from "@mui/icons-material/Mood";
import TrendingUpIcon from "@mui/icons-material/TrendingUp";
import TaskAltIcon from "@mui/icons-material/TaskAlt";

const DetailRow = ({ icon, label, value }) => (
  <>
    <Box
      sx={{
        display: "flex",
        alignItems: "center",
        gap: 2,
        py: 1.5,
      }}
    >
      {icon}

      <Box>
        <Typography
          variant="caption"
          color="text.secondary"
        >
          {label}
        </Typography>

        <Typography fontWeight={600}>
          {value || "-"}
        </Typography>
      </Box>
    </Box>

    <Divider />
  </>
);

export default function InteractionForm({ data }) {
  return (
    <Paper
      elevation={3}
      sx={{
        p: 3,
        borderRadius: 3,
        height: "100%",
      }}
    >
      <Typography
        variant="h5"
        gutterBottom
        fontWeight={700}
      >
        Interaction Details
      </Typography>

      <Divider sx={{ mb: 2 }} />

      <DetailRow
        icon={<PersonIcon color="primary" />}
        label="Doctor"
        value={data?.hcp_name}
      />

      <DetailRow
        icon={<ChatIcon color="primary" />}
        label="Interaction Type"
        value={data?.interaction_type}
      />

      <DetailRow
        icon={<EventIcon color="primary" />}
        label="Date"
        value={data?.date}
      />

      <DetailRow
        icon={<MedicationIcon color="primary" />}
        label="Topic Discussed"
        value={data?.topics_discussed}
      />

      <DetailRow
        icon={<MoodIcon color="primary" />}
        label="Sentiment"
        value={data?.sentiment}
      />

      <DetailRow
        icon={<TrendingUpIcon color="primary" />}
        label="Outcome"
        value={data?.outcomes}
      />

      <Box
        sx={{
          display: "flex",
          gap: 2,
          alignItems: "center",
          pt: 2,
        }}
      >
        <TaskAltIcon color="primary" />

        <Box>
          <Typography
            variant="caption"
            color="text.secondary"
          >
            Follow Up
          </Typography>

          <Typography fontWeight={600}>
            {data?.follow_up_actions || "-"}
          </Typography>
        </Box>
      </Box>
    </Paper>
  );
}