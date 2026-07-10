import { createSlice } from "@reduxjs/toolkit";

const initialState = {
  hcpName: "",
  interactionType: "",
  date: "",
  time: "",
  attendees: "",
  topicsDiscussed: "",
  materialsShared: "",
  samplesDistributed: "",
  sentiment: "",
 outcomes: "",
  followUpActions: "",
  aiSuggestions: [],
};

const interactionSlice = createSlice({
  name: "interaction",
  initialState,
  reducers: {
    updateInteraction: (state, action) => {
      return {
        ...state,
        ...action.payload,
      };
    },

    resetInteraction: () => initialState,
  },
});

export const { updateInteraction, resetInteraction } =
  interactionSlice.actions;

export default interactionSlice.reducer;