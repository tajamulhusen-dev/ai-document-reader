interface Props {
  text: string;
}

export default function DocumentText({ text }: Props) {
  return (
    <div className="text-panel">
      <h2>Extracted Text</h2>
      <div className="text-content">{text}</div>
    </div>
  );
}
