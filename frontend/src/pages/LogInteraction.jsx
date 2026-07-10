import { useState } from "react";

import Header from "../components/common/Header";
import MainLayout from "../components/layout/MainLayout";
import InteractionForm from "../components/form/InteractionForm";
import ChatPanel from "../components/chat/ChatPanel";

const LogInteraction = () => {
  const [interactionData, setInteractionData] = useState(null);

  return (
    <>
      <Header />

      <MainLayout
        left={<InteractionForm data={interactionData} />}
        right={
          <ChatPanel
            setInteractionData={setInteractionData}
          />
        }
      />
    </>
  );
};

export default LogInteraction;