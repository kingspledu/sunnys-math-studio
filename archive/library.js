const list = document.querySelector("#groups");
const search = document.querySelector("#search");
const grouped = Object.groupBy(worksheetCatalog, (file) => file.group);

function addLink(parent, label, url, download = false) {
  const anchor = document.createElement("a");
  anchor.href = url;
  anchor.textContent = label;
  if (download) anchor.download = "";
  parent.append(anchor);
}

function showFiles() {
  list.replaceChildren();
  const query = search.value.trim().toLowerCase();
  let count = 0;
  Object.entries(grouped).forEach(([group, files]) => {
    const visible = files.filter((file) => [file.title, file.path, group].join(" ").toLowerCase().includes(query));
    if (!visible.length) return;
    const section = document.createElement("section");
    section.className = "file-group";
    const heading = document.createElement("h3");
    heading.textContent = group;
    section.append(heading);
    visible.forEach((file) => {
      const row = document.createElement("div");
      row.className = "file-row";
      const info = document.createElement("div");
      const title = document.createElement("p");
      title.textContent = file.title;
      const meta = document.createElement("p");
      meta.className = "file-meta";
      meta.textContent = `${file.pages}쪽 · ${Math.ceil(file.bytes / 1024).toLocaleString()} KB · ${file.status}`;
      info.append(title, meta);
      const actions = document.createElement("div");
      actions.className = "file-actions";
      addLink(actions, "PDF 열기", "../" + file.path);
      addLink(actions, "다운로드", "../" + file.path, true);
      if (file.builder) addLink(actions, "생성 코드", "../" + file.builder);
      row.append(info, actions);
      section.append(row);
    });
    count += visible.length;
    list.append(section);
  });
  document.querySelector("#results").textContent = count ? `PDF ${count}개` : "일치하는 PDF가 없습니다.";
}

const units = document.querySelector("#units");
curriculumUnits.forEach((unit) => {
  const panel = document.createElement("details");
  const heading = document.createElement("summary");
  heading.textContent = unit.title;
  const topics = document.createElement("ul");
  unit.lessons.forEach((lesson) => {
    const item = document.createElement("li");
    const target = lesson.unit ? " · " + lesson.unit : "";
    addLink(item, lesson.title + " · Khan Academy" + target, lesson.url);
    topics.append(item);
  });
  panel.append(heading, topics);
  units.append(panel);
});
search.addEventListener("input", showFiles);
showFiles();
